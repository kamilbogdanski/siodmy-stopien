// p: gdzie wisi kropka [x, y, wysokość]; at: gdzie staje detektyw; x, y, z, r: miejsce i obrót postaci
const UKLAD_BAR = {
  start: [-40, -23, 1.4],
  from: { ulica: [-40, -23, 1.4] },
  punkty: {
    sza: { p: [-8.5, 31, 12], at: [-9, 26] },
    men: { p: [-47, -12, 17], at: [-42, -12] },
    pla1: { p: [39, 36, 18], at: [34, 24] },
    sto: { p: [36, 16, 11], at: [32, 9] },
    wyj: { p: [-47, -23.5, 13], at: [-43, -23] },
  },
  postacie: {
    bruno: { x: -40.5, y: 8, z: 0, r: 1.57, at: [-26, 8] },
    lena: { x: 4, y: 30.8, z: 1.6, r: 0, pose: 'sit', look: false, at: [4, 14] },
    wera: { x: 4, y: 30.8, z: 1.6, r: 0, pose: 'sit', look: false, at: [4, 14] },
  },
};
