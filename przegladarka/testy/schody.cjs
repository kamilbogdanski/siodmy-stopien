// Sprawdza stopy na schodach: node testy/schody.cjs [folder na zrzuty]
// Tolerancja 0.15 w poziomie to 1,5 cm. Prowadzi detektywa w górę i w dół klatką po klatce; mierzy, czy but wchodzi w stopień i czy się ślizga.
const { run } = require('./przegladarka.cjs'), fs = require('fs');
const kat = process.argv[2];
const TRASY = { 'dol-gora': [[-22, 1], [-22, 26]], 'gora-dol': [[-22, 26], [-22, 1]], 'gora2': [[-20, 29], [14, 29]], 'dol2': [[14, 29], [-20, 29]], 'stoi': [[-9, 27], [-9, 29]], 'stoi2': [[-22, 8], [-22, 13]], 'stoi3': [[-22, 18], [-22, 12]], 'bokiem': [[-26, 13], [-18, 13]], 'wspak': [[-26, 9], [-18, 14]], 'zakret': [[-24, 0], [16, 27]], 'zawraca': [[-22, 4], [-22, 26], [-24, 2]], 'zawraca2': [[14, 29], [-18, 29], [10, 27]], 'klawisz-w': [[-22, 14], [-22, 14.2], 'w'], 'klawisz-s': [[-22, 14], [-22, 14.2], 's'] };
const KT = (process.env.T || Object.keys(TRASY).join()).split(',');
run(async (p) => {
  await p.evaluate(() => { window.kl = setInterval(() => { const b = [...document.querySelectorAll('#ch .op')][0] || document.querySelector('#zoom.on .go'); if (b) b.click(); }, 30); document.querySelector('#start').click(); });
  await p.waitForFunction(() => !GAME.busy && GAME.hots.length);
  await p.evaluate(() => GAME.go('schody')); await p.waitForTimeout(400); await p.waitForFunction(() => !GAME.busy);
  await p.evaluate(() => { window.FAST = 0; window.reczne = 1; window.czas = performance.now(); });
  await p.waitForTimeout(200);
  let zle = 0;
  if (kat) for (let i = 0; i < 8; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, -240); await p.evaluate(() => step(16.7)); }
  for (const n of KT) {
    const [a, b, c2] = TRASY[n];
    await p.evaluate(([a, b]) => { const h = GAME.hero(); h.sto = null; /* przeniesienie: stopy od nowa */ h.at(a[0], a[1], GAME.nav().z(...a), Math.atan2(b[0] - a[0], a[1] - b[1])); for (let i = 0; i < 40; i++) step(16.7); GAME.idz(b[0], b[1]); window.PM = []; }, [a, b]);
    let kl = 0, koniec = 0, po = 0, W = [];
    while (!koniec && kl < 1500) {
      const r = await p.evaluate(() => {
        const o = [], h = GAME.hero(), g = h.m.geometry, I = g.attributes.skinIndex.array, S = g.attributes.skinWeight.array, V = h.m.position.clone();
        window.WB ??= [[48, 49], [52, 53]].map((L) => { const u = []; for (let i = 0; i < g.attributes.position.count; i++) { let w = 0; for (let j = 0; j < 4; j++) if (L.includes(I[i * 4 + j])) w += S[i * 4 + j]; if (w > 250) u.push(i); } return u; });
        for (let q = 0; q < 6; q++) {
          step(16.7); h.o.updateMatrixWorld(true); h.m.skeleton.update();
          const e = [];
          WB.forEach((L, k) => { let gl = -9, dol = 99, sx = 0, sy = 0; for (const i of L) { V.fromBufferAttribute(g.attributes.position, i); h.m.applyBoneTransform(i, V); h.m.localToWorld(V); const d = Math.min(...[[0, 0], [0.15, 0], [-0.15, 0], [0, 0.15], [0, -0.15]].map(([a, b]) => GAME.podStopa(V.x + a, V.y + b, h.o.position.z))) - V.z; if (d > gl) { gl = d; } dol = Math.min(dol, -d); } const m = h.bn[k ? 52 : 48].matrixWorld.elements; e.push(+gl.toFixed(2), +m[12].toFixed(2), +m[13].toFixed(2), +m[14].toFixed(2)); });
          const H = h.bn[GAME.kosc('L Hand')].matrixWorld.elements; if (GAME.schodyTu(h.o.position.x, h.o.position.y)?.k > 0.9 && h.w > 0.95) PM.push((H[12] - h.o.position.x) * Math.sin(h.ang) - (H[13] - h.o.position.y) * Math.cos(h.ang));
          o.push([+h.o.position.x.toFixed(2), +h.o.position.y.toFixed(2), +h.o.position.z.toFixed(2), +h.sp.toFixed(1), ...e]);
        }
        return { o, k: !GAME.path().length && !h.sp };
      });
      W.push(...r.o); kl += 6; if (c2?.big) { if (kl == 6) await p.keyboard.down(c2); if (kl == 90) await p.keyboard.up(c2); } else if (c2 && kl == 90) await p.evaluate((c) => GAME.idz(...c), c2); if (r.k && ++po > 8 && kl > 120) koniec = 1;
      if (kat && (kl / 6) % +(process.env.C || 2) == 0 && kl >= +(process.env.OD || 0) && kl <= +(process.env.DO || 1e9)) { fs.mkdirSync(kat, { recursive: true }); const c = await p.evaluate(() => GAME.scr(...GAME.hero().o.position.toArray())); await p.screenshot({ path: `${kat}/${n}-${String(kl).padStart(4, '0')}.png`, clip: { x: Math.max(0, Math.min(1280 - 260, c[0] - 130)), y: Math.max(0, Math.min(720 - 300, c[1] - 220)), width: 260, height: 300 } }); }
    }
    const gl = Math.max(...W.flatMap((w) => [w[4], w[8]])), sk = Math.max(...W.slice(1).flatMap((w, i) => [5, 9].map((j) => Math.hypot(w[j] - W[i][j], w[j + 1] - W[i][j + 1], w[j + 2] - W[i][j + 2])))), pow = W.filter((w) => Math.min(w[4], w[8]) < -0.6 && Math.max(w[4], w[8]) < -0.45).length;
    console.log(n, 'klatek', W.length, 'zagłębienie buta', gl.toFixed(2), 'największy ruch stopy na klatkę', sk.toFixed(2), 'klatek z obiema stopami w powietrzu', pow);
    if (process.env.D) console.log(W.filter((w, i) => i % +process.env.D == 0).map((w) => w.join('\t')).join('\n'));
    if (process.env.X) W.forEach((w, i) => { if (Math.max(w[4], w[8]) > 0.2) console.log('  ', i, w.join(' ')); });
    const wis = W.filter((w) => Math.max(w[4], w[8]) < -0.7).length; console.log('   klatek, w których obie stopy są ponad 7 cm nad stopniem:', wis);
    if (gl > 0.35) zle = 'but wchodzi w stopień';
    // ręka ma się wahać w przód i w tył razem z krokiem (na płaskim ok. 4.6)
    const reka = await p.evaluate(() => Math.max(...PM) - Math.min(...PM));
    if (['dol-gora', 'gora-dol', 'gora2', 'dol2'].includes(n)) { console.log('   zakres ruchu lewej ręki:', reka.toFixed(1)); if (!(reka > 3)) zle = 'ręce nie ruszają się na schodach'; }
  }
  if (zle) throw new Error(zle);
}, kat ? { width: 1280, height: 720 } : { width: 480, height: 300 }, { init: () => { const r = requestAnimationFrame.bind(window); let q = []; window.requestAnimationFrame = (f) => (window.reczne ? q.push(f) : r((t) => (window.reczne ? q.push(f) : f(t)))); window.step = (ms) => { window.czas += ms; const L = q; q = []; L.forEach((f) => f(window.czas)); }; } })
  .then(() => console.log('OK schody'), (e) => { console.log('BŁĄD', String(e).slice(0, 600)); process.exitCode = 1; });
