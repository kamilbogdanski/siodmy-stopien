// Kolejność składania plików. Wszystkie trafiają do jednego skryptu, więc widzą się nawzajem bez importów.
// Nowy plik z rozmową, miejscem albo mechaniką trzeba tu dopisać.
export const MIEJSCA = ['biuro', 'ulica', 'bar', 'schody', 'm14', 'lab', 'komisariat', 'sadowa', 'willa', 'cmentarz'];
export const POSTACIE = ['tomasz', 'nadia', 'marek', 'lena', 'bruno', 'halski', 'wera', 'kania'];
export const KOD = [
  'dzwiek/muzyka.js',
  'dzwiek/lektor.js',
  'silnik/rdzen.js',
  'silnik/postac.js',
  'silnik/stopy.js',
  'silnik/wnetrze.js',
  'silnik/chodzenie.js',
  'silnik/petla.js',
  'silnik/sterowanie.js',
  'postacie/imiona.js',
  'silnik/portret.js',
  'silnik/rozmowa.js',
  'silnik/ekrany.js',
  'silnik/stan.js',
  'grafika/czolowka-obraz.js',
  'grafika/logo.js',
  'fabula/czolowka.js',
  'silnik/menu.js',
  'fabula/dowody.js',
  'fabula/wnioski.js',
  'postacie/osoby.js',
  'fabula/dziennik.js',
  ...MIEJSCA.flatMap((m) => [`scenografia/${m}/uklad.js`, `fabula/miejsca/${m}.js`]),
  'fabula/miejsca/spis.js',
  ...['lena', 'bruno', 'nadia', 'marek', 'halski', 'wera', 'kania'].map((p) => `fabula/rozmowy/${p}.js`),
  'fabula/final.js',
  'zakonczenia/sciezki.js',
  'zakonczenia/opisy.js',
  'silnik/start.js',
];
export const STYLE = ['czcionki', 'podstawa', 'gra', 'rozmowa', 'ekrany', 'dopasowanie', 'czolowka-i-menu'].map(
  (s) => `grafika/style/${s}.css`,
);
