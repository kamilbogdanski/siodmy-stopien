// Lista miejsc po kliknięciu samochodu i obrazy przy oglądaniu: node testy/samochod.cjs [katalog na zrzuty]
const { run } = require('./przegladarka.cjs');
const dir = process.argv[2];
run(async (p) => {
  const zrzut = (n) => dir && p.screenshot({ path: `${dir}/${n}.png` });
  const rowne = (a, b, co) => {
    if (JSON.stringify(a) != JSON.stringify(b)) throw new Error(`${co}: jest ${JSON.stringify(a)}, powinno być ${JSON.stringify(b)}`);
  };
  await p.evaluate(() => {
    window.kl = setInterval(() => document.querySelector('#ch .op')?.click(), 40);
    document.querySelector('#start').click();
  });
  const wolne = () => p.waitForFunction(() => !GAME.busy && !document.querySelector('#title') && !document.querySelector('#dlg.on'), null, { timeout: 40000, polling: 50 });
  await wolne();
  await p.evaluate(async () => {
    GAME.G.ded.add('prad');
    GAME.G.clues.add('klucze');
    await GAME.go('ulica');
  });
  await wolne();
  const uzyj = (id) => p.evaluate((id) => GAME.useHot(GAME.hots.find((h) => h.id == id)), id);
  await uzyj('pla');
  await p.waitForSelector('#zoom.on', { timeout: 30000 });
  rowne(await p.textContent('#zoom h3'), 'Reklama Pamięci', 'podpis obrazu');
  await p.waitForTimeout(600);
  await zrzut('obraz');
  await p.click('#zoom .go');
  await wolne();
  await uzyj('sam');
  await p.waitForSelector('#map.on', { timeout: 30000 });
  rowne(await p.textContent('#map h2'), 'Dokąd jedziemy?', 'tytuł');
  rowne(await p.$$eval('#map [data-k]', (b) => b.map((x) => x.dataset.k)), ['biuro', 'sadowa'], 'lista miejsc');
  await p.waitForTimeout(600);
  await zrzut('samochod');
  await p.click('#map [data-c]');
  await wolne();
  await zrzut('ulica');
  await uzyj('sam');
  await p.click('#map.on [data-k="sadowa"]');
  await p.waitForFunction(() => GAME.G.room == 'sadowa', null, { timeout: 20000 });
  await wolne();
  await p.click('#bM');
  rowne(await p.$$eval('#map [data-k]', (b) => b.length), 10, 'mapa dalej pokazuje wszystkie miejsca');
  rowne(await p.textContent('#map h2'), 'Dokąd teraz?', 'tytuł mapy');
  console.log('OK samochód i obrazy');
});
