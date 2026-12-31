// p: gdzie wisi kropka [x, y, wysokość]; at: gdzie staje detektyw; x, y, z, r: miejsce i obrót postaci
const UKLAD_BIURO = {
  start: [-6, -12, 0.6],
  from: { ulica: [-24, -18, 1.4] },
  punkty: {
    sek: { p: [-3.4, 8, 11], at: [-4, 1] },
    akta: { p: [-6.4, 6, 9.5], at: [-7, 1] },
    foto: { p: [6.4, 6, 9.5], at: [4, 1] },
    szu: { p: [11.6, 3, 5], at: [11, -1] },
    tab: { p: [-33, 8, 17], at: [-26, 8] },
    okno: { p: [7, 29, 17], at: [-1, 22] },
    kan: { p: [24, 24, 8], at: [18, 18] },
    tv: { p: [29, 4, 12], at: [22, 2] },
    wyj: { p: [-33, -18, 13], at: [-28, -18] },
  },
  postacie: {
    wera: { x: -31, y: -18, r: 1.35 },
    lena: { x: 9, y: -8, r: 2.6 },
  },
};
