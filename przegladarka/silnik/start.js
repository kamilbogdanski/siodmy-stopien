$('#fade').style.opacity = 0;
$('#start').disabled = false;
const begin = async (g) => {
  snd.init();
  snd.cine('end');
  G = g;
  $('#fade').style.opacity = 1;
  await wait(500);
  film.stop();
  $('#title').remove();
  await go(G.room, { quiet: 1 });
};
$('#start').onclick = () => {
  const b = $('#start');
  if (load() && !b.classList.contains('ask')) {
    b.classList.add('ask');
    b.firstChild.textContent = 'Zacząć od nowa? Zapis zniknie';
    snd.click();
    setTimeout(bezZapisu, 4000);
    return;
  }
  begin(fresh());
};
$('#cont').onclick = () => begin(load());
window.addEventListener('contextmenu', (e) => e.preventDefault());
window.GAME = {
  say,
  menu,
  czolowka,
  film,
  scr,
  get G() {
    return G;
  },
  set G(g) {
    G = g;
  },
  go,
  ROOMS,
  END,
  CL,
  DED,
  get busy() {
    return busy;
  },
  get hots() {
    return hots;
  },
  get npcs() {
    return npcs;
  },
  hero: () => hero,
  podStopa,
  kosc: BI,
  schodyTu,
  useHot,
  give,
  refresh,
  setFlash,
  aim,
  scene,
  finale,
  runPend,
  look: (p) => {
    path = [];
    hero.face(p[0], p[1]);
  },
  walkClick,
  idz: walkTo,
  path: () => path,
  nav: () => nav,
  frame: () => [cam.right, vw],
};
requestAnimationFrame(frame);
