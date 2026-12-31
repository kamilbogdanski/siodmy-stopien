// wczytuje wszystkie paczki głosów w przeglądarce i dekoduje każde nagranie
const { run } = require('./przegladarka.cjs');
run(async (p) => {
  await p.evaluate(() => { window.WSZ = {}; const o = window.GLOSY; window.GLOSY = (n, x) => { Object.assign(WSZ, x); o && o(n, x); }; });
  for (let n = 0; n < 9; n++) await p.addScriptTag({ url: `glosy/g${n}.js` });
  console.log(await p.evaluate(async () => {
    const ac = new OfflineAudioContext(1, 32000, 32000); let s = 0, zle = [], n = 0;
    for (const k in WSZ) { try { const u = Uint8Array.from(atob(WSZ[k]), (c) => c.charCodeAt(0)); const b = await ac.decodeAudioData(u.buffer); s += b.duration; n++; if (b.duration < 0.3) zle.push(k); } catch (e) { zle.push(k); } }
    return JSON.stringify({ n, sekundy: Math.round(s), zle, brak: [...GLOS_BRAK] });
  }));
}).then(() => process.exit(0), (e) => { console.log('BŁĄD', e.message); process.exit(1); });
