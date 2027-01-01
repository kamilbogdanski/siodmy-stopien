// p: gdzie wisi kropka [x, y, wysokość]; at: gdzie staje detektyw; x, y, z, r: miejsce i obrót postaci
const UKLAD_ULICA = {
  start: [4, 6, 0.3],
  from: { biuro: [30, -4, -0.5], bar: [-18, 22, 0], schody: [14, 22, 0] },
  punkty: {
    aut: { p: [-2, 24, 14], at: [-2, 18] },
    dom: { p: [23, 30, 12], at: [23, 24] },
    pla: { p: [-58, 22, 18], at: [-48, 20] },
    wit: { p: [-42, 31, 13], at: [-42, 24] },
    gra: { p: [1, 30, 26], at: [6, 21] },
    bar: { p: [-18.5, 31, 12], at: [-18.5, 23] },
    bra: { p: [14, 31, 12], at: [14, 23] },
    sam: { p: [38, -20, 12], at: [30, -7] },
  },
  postacie: {},
};
