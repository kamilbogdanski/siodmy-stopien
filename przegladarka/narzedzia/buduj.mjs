// Składa moduły w grę: gotowe/index.html i gotowe/glosy/. Uruchom: node narzedzia/buduj.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { KOD, STYLE, MIEJSCA, POSTACIE } from './kolejnosc.mjs';

const R = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const p = (f) => path.join(R, f);
const tekst = (f) => fs.readFileSync(p(f), 'utf8').replace(/\r\n/g, '\n');
const json = (f) => JSON.parse(tekst(f));
const b64 = (f) => fs.readFileSync(p(f)).toString('base64');

// obraz może być w formacie webp, png albo jpg, byle był jeden o danej nazwie
const TYPY = { webp: 'webp', png: 'png', jpg: 'jpeg', jpeg: 'jpeg' };
function obraz(nazwa) {
  const jest = Object.keys(TYPY).filter((r) => fs.existsSync(p(`${nazwa}.${r}`)));
  if (jest.length !== 1)
    throw new Error(
      jest.length ? `Dwa obrazy o tej samej nazwie: ${nazwa} (${jest.join(', ')}). Zostaw jeden.` : `Brakuje obrazu: ${nazwa}`,
    );
  return `data:image/${TYPY[jest[0]]};base64,${b64(`${nazwa}.${jest[0]}`)}`;
}
const obrazy = (folder) => {
  const o = {};
  for (const f of fs.readdirSync(p(folder)).sort()) {
    const m = f.match(/^(.+)\.(webp|png|jpe?g)$/);
    if (m) o[m[1]] = obraz(`${folder}/${m[1]}`);
  }
  return o;
};

const A = { rooms: {}, ch: {}, por: {}, clue: obrazy('grafika/dowody'), th: {}, film: obrazy('grafika/film') };
for (const n of MIEJSCA) {
  const d = `scenografia/${n}`;
  A.rooms[n] = {
    ...json(`${d}/siatka.json`),
    lights: json(`${d}/swiatla.json`),
    bg: obraz(`${d}/tlo`),
    alb: obraz(`${d}/albedo`),
    b: b64(`${d}/bryla.bin`),
  };
  A.th[n] = obraz(`${d}/miniatura`);
}
for (const n of POSTACIE) {
  const d = `postacie/${n}`;
  A.ch[n] = { ...json(`${d}/model.json`), b: b64(`${d}/model.bin`), c: obraz(`${d}/kolor`), n: obraz(`${d}/faktura`) };
  A.por[n] = obraz(`${d}/portret`);
}
const mimika = json('postacie/mimika.json');
A.mim = {};
for (const n of POSTACIE) A.mim[n] = { ...mimika[n], a: obraz(`postacie/${n}/mimika`), g: obraz(`postacie/${n}/glebia`) };
A.usta = json('dzwiek/glosy/usta.json');
A.anim = json('postacie/ruch.json');

// ostrzejsze tła dla komputerów: te same pliki co w Godocie, wczytywane dopiero po wejściu do wnętrza
const tla = MIEJSCA.flatMap((n) => [
  [`../scenografia/${n}/tlo.webp`, `${n}.webp`],
  [`../scenografia/${n}/kolor.webp`, `${n}-kolor.webp`],
]);
A.duze = tla.every(([z]) => fs.existsSync(p(z))) ? 1 : 0;

// głosy: osobne mp3 łączone w paczki, które gra dociąga po włączeniu lektora
const spis = json('dzwiek/glosy/spis.json');
const paczki = [];
A.glos = { ix: {}, n: 0 };
let brak = 0;
for (const { plik, paczka } of spis) {
  if (!fs.existsSync(p(`dzwiek/glosy/${plik}.mp3`))) {
    brak++;
    continue;
  }
  A.glos.ix[plik] = paczka;
  (paczki[paczka] ??= {})[plik] = b64(`dzwiek/glosy/${plik}.mp3`);
}
A.glos.n = paczki.length;

const css = STYLE.map(tekst)
  .join('\n')
  .replace(/url\(\.\.\/czcionki\/([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${b64(`grafika/czcionki/${f}`)})`);
const js = `const A=${JSON.stringify(A)};\n` + KOD.map((f) => `// ==== ${f} ====\n${tekst(f)}`).join('\n');
const html =
  tekst('silnik/strona.html')
    .trimEnd()
    .replace('/*STYLE*/', () => css) + `\n${tekst('silnik/licencje.html')}<script type="module">\n${js}\n</script></body></html>\n`;

fs.rmSync(p('gotowe/glosy'), { recursive: true, force: true });
fs.mkdirSync(p('gotowe/glosy'), { recursive: true });
fs.writeFileSync(p('gotowe/index.html'), html);
fs.rmSync(p('gotowe/tla'), { recursive: true, force: true });
if (A.duze) {
  fs.mkdirSync(p('gotowe/tla'));
  for (const [z, d] of tla) fs.copyFileSync(p(z), p(`gotowe/tla/${d}`));
}
paczki.forEach((o, n) => fs.writeFileSync(p(`gotowe/glosy/g${n}.js`), `GLOSY(${n},${JSON.stringify(o)});`));
console.log(
  `gotowe/index.html: ${(html.length / 1e6).toFixed(2)} MB, nagrań: ${spis.length - brak}${brak ? `, bez nagrania: ${brak}` : ''}`,
);
