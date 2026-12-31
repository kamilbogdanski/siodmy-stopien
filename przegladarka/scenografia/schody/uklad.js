// p: gdzie wisi kropka [x, y, wysokość]; at: gdzie staje detektyw; x, y, z, r: miejsce i obrót postaci
const UKLAD_SCHODY = {
  start: [4, -24, 3.1],
  from: { m14: [-22, -20, 1.4] },
  punkty: {
    bez: { p: [-28, 1, 14], at: [-24, 1] },
    kre: { p: [-22, 28, 18.5], at: [-26, 22.5] },
    por: { p: [-2, 23, 34], at: [-2, 29] },
    spi: { p: [-9, 28, 22], at: [-9, 29] },
    win: { p: [27, 35, 43], at: [25, 30] },
    rek: { p: [21, 35, 39], at: [20, 30] },
    d14: { p: [-30, -20, 14], at: [-24, -20] },
    wyj: { p: [4, -32, 3], at: [4, -28] },
  },
  // biegi schodów dla stóp (silnik/stopy.js)
  biegi: [
    { os: 'y', od: 5.8, krok: 1.6, n: 10, dol: 0, wys: 1.7, bok: [-30, -16.8] },
    { os: 'x', od: -14.1, krok: 1.75, n: 14, dol: 17, wys: 17 / 14, bok: [23, 36] },
  ],
  postacie: {},
};
