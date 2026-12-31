// uruchamia złożoną grę (gotowe/index.html) w Chromium; biblioteka three idzie z node_modules, bez internetu
const { chromium } = require('playwright');
const fs = require('fs'),
  path = require('path'),
  url = require('url');
const R = path.resolve(__dirname, '..'),
  T = process.env.THREE_DIR || path.join(R, 'node_modules/three');
exports.run = async (f, vp = { width: 640, height: 400 }, o = {}) => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: vp, hasTouch: !!o.touch, isMobile: !!o.touch })).newPage();
  if (o.init) await p.addInitScript(o.init);
  const bledy = [];
  p.on('pageerror', (e) => bledy.push(String(e.stack || e).slice(0, 400)));
  p.on('console', (m) => m.type() == 'error' && bledy.push(m.text().slice(0, 300)));
  await p.route(/three@/, (r) =>
    r.fulfill({
      contentType: 'text/javascript',
      headers: { 'access-control-allow-origin': '*' },
      body: fs.readFileSync(path.join(T, 'build', r.request().url().split('/build/')[1])),
    }),
  );
  if (!o.wolno)
    await p.addInitScript(() => {
      window.FAST = 1;
    });
  try {
    await p.goto(url.pathToFileURL(o.plik || path.join(R, 'gotowe/index.html')).href);
    await p.waitForFunction(() => window.GAME, { timeout: 30000 });
    if (!o.czolowka) await p.evaluate(() => GAME.menu());
    await f(p);
  } finally {
    await b.close();
  }
  if (bledy.length) throw new Error('błędy na stronie:\n' + bledy.slice(0, 4).join('\n'));
};
