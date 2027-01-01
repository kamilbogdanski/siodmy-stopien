// czy detektyw omija inne osoby i dalej dochodzi do każdego punktu: node testy/omijanie.mjs (w folderze przegladarka)
import fs from 'node:fs';
const kod = fs.readFileSync('silnik/chodzenie.js', 'utf8').split('function walkTo')[0];
const czytaj = (n, p) => fs.readFileSync(`scenografia/${n}/${p}`, 'utf8');
let zle = 0;
for (const n of fs.readdirSync('scenografia')) {
  if (!fs.existsSync(`scenografia/${n}/uklad.js`)) continue;
  const U = new Function(czytaj(n, 'uklad.js') + `;return UKLAD_${n.toUpperCase()}`)();
  const RM = { nav: JSON.parse(czytaj(n, 'siatka.json')).nav };
  for (const [o, P] of Object.entries(U.postacie)) {
    const npcs = [{ f: { o: { position: P } } }];
    const nav = new Function('RM', 'npcs', 'lerp', kod + ';return nav')(RM, npcs, (a, b, t) => a + (b - a) * t);
    const pkt = { start: U.start, rozmowa: P.at || [P.x + Math.sin(P.r) * 8, P.y - Math.cos(P.r) * 8] };
    for (const [k, v] of Object.entries(U.from || {})) pkt['z ' + k] = v;
    for (const [k, v] of Object.entries(U.punkty)) pkt[k] = v.at || v.p;
    const bezOsob = (a, g) => ((RM.nav.b = null), nav.path(a[0], a[1], g));
    let blisko = 99, przed = 99, drog = 0;
    const odleglosc = (a, sc) => {
      let m = 99, q = a;
      for (const b of sc) {
        for (let t = 0; t <= 1; t += 0.05) m = Math.min(m, nav.osoba(q[0] + (b[0] - q[0]) * t, q[1] + (b[1] - q[1]) * t));
        q = b;
      }
      return m;
    };
    for (const [i, a0] of Object.entries(pkt))
      for (const [j, b] of Object.entries(pkt)) {
        if (i == j) continue;
        nav.osoby();
        const s = nav.near(a0[0], a0[1]), g = nav.near(b[0], b[1]), a = [(s % RM.nav.w) + RM.nav.x, ((s / RM.nav.w) | 0) + RM.nav.y];
        const d = nav.path(a[0], a[1], g), stare = bezOsob(a, g);
        drog++;
        przed = Math.min(przed, odleglosc(a, stare));
        blisko = Math.min(blisko, odleglosc(a, d));
        if (!d.length && s != g && stare.length) zle++, console.log('BRAK DROGI', n, o, i, j);
      }
    if (blisko < 5) zle++;
    console.log(n, o, 'dróg', drog, 'najbliżej', blisko.toFixed(1), 'wcześniej', przed.toFixed(1));
  }
}
console.log(zle ? 'ŹLE ' + zle : 'OK omijanie');
