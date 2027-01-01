// ── stan i lokacje ──
let G;
const fresh = () => ({ room: 'biuro', clues: new Set(), ded: new Set(), f: {} });
const KEY = 'akta-echo4';
const save = () => {
    try {
      localStorage[KEY] = JSON.stringify({ ...G, clues: [...G.clues], ded: [...G.ded], pend: null });
    } catch (e) {}
  },
  load = () => {
    try {
      const s = JSON.parse(localStorage[KEY]);
      return { ...s, clues: new Set(s.clues), ded: new Set(s.ded) };
    } catch (e) {
      return null;
    }
  },
  ends = () => {
    try {
      return JSON.parse(localStorage[KEY + '-e'] || '[]');
    } catch (e) {
      return [];
    }
  };
const has = (...k) => k.every((x) => G.clues.has(x)),
  knows = (...k) => k.every((x) => G.ded.has(x));
function useHot(q) {
  if (busy) return;
  pan.set(0, 0);
  const [x, y, z] = q.f
    ? [q.f.o.position.x + Math.sin(q.f.ang) * 8, q.f.o.position.y - Math.cos(q.f.ang) * 8, q.f.o.position.z]
    : [...(q.at || q.p), q.at?.[2] ?? Math.max(0, q.p[2] - 10)];
  walkTo(
    x,
    y,
    () => {
      hero.face(q.p[0], q.p[1]);
      G.f['s_' + q.id] = 1;
      q.el.classList.add('seen');
      if (q.to) go(q.to);
      else scene(q.run);
    },
    z,
  );
}
// miejsca dodatkowe zapowiada komunikat, bo cel w dzienniku o nich nie mówi
const ZAPOWIEDZ = ['komisariat', 'sadowa', 'willa', 'cmentarz'];
function noweMiejsca() {
  const n = ZAPOWIEDZ.filter((k) => !G.f['m_' + k] && ROOMS[k].open());
  if (!n.length) return;
  n.forEach((k) => (G.f['m_' + k] = 1));
  $('#bM').classList.add('new');
  setTimeout(() => {
    toast((n.length > 1 ? 'Nowe miejsca na mapie: ' : 'Nowe miejsce na mapie: ') + n.map((k) => ROOMS[k].n).join('; '));
    if (!busy) n.forEach((k) => GL.add('I', 'Nowe miejsce na mapie: ' + ROOMS[k].n));
  }, 2800);
}
function refresh() {
  if (!RM) return;
  noweMiejsca();
  const r = ROOMS[G.room];
  $('#where b').textContent = r.n;
  $('#where span').textContent = goal();
  $('#bN').classList.toggle('new', !!G.new);
  G.new = 0;
  const ps = r.npcs?.() || [];
  npcs = npcs.filter((n) => {
    if (ps.find((p) => p.id == n.id)) return true;
    n.f.kill();
    return false;
  });
  for (const p of ps)
    if (!npcs.find((n) => n.id == p.id)) {
      const f = new Fig(p.id).at(p.x, p.y, p.z ?? Math.max(0, nav.z(p.x, p.y)), p.r || 0);
      f.pose = p.pose || 'idle';
      f.m.castShadow = true;
      npcs.push({ id: p.id, f, look: p.look, p });
    }
  nav.osoby();
  const old = new Map(hots.map((q) => [q.id, q]));
  const L = [
    ...(r.hots || []).filter((q) => !q.if || q.if()),
    ...ps
      .filter((p) => p.run)
      .map((p) => ({ id: 'n_' + p.id, l: p.l, npc: 1, h: 21, f: npcs.find((n) => n.id == p.id).f, p: [p.x, p.y, 20], run: p.run })),
  ];
  hots.forEach((q) => q.el.remove());
  hots = L.map((q) => {
    q = { ...q };
    const e = document.createElement('button');
    e.className = 'h' + (q.npc ? ' npc' : q.to || q.wyjscie ? ' exit' : q.hid ? ' hid' : '') + (G.f['s_' + q.id] && !q.to && !q.wyjscie && !q.npc ? ' seen' : '');
    e.innerHTML = `<span></span>`;
    e.firstChild.textContent = q.l;
    e.setAttribute('aria-label', q.l);
    e.onclick = () => useHot(q);
    q.el = e;
    q.found = old.get(q.id)?.found || (q.hid && G.f['s_' + q.id]);
    $('#hots').append(e);
    return q;
  });
}
async function go(id, o = {}) {
  setBusy(1);
  await fade(1);
  if (!o.quiet && id != G.room) snd.door();
  const from = G.room;
  G.room = id;
  await loadRoom(id);
  const r = ROOMS[id];
  if (!hero) hero = new Fig('tomasz');
  hero.fix = 0;
  hero.pose = 'idle';
  const e = r.from?.[from] || r.start;
  hero.at(e[0], e[1], Math.max(0, nav.z(e[0], e[1])), e[2] || 0);
  path = [];
  mark.t = 0;
  pan.set(0, 0);
  snap = 1;
  dark = 0;
  snd.room(id);
  refresh();
  save();
  GL.say('I', r.n);
  {
    RM.lit.visible = spot.visible = true;
    R.render(S, cam);
    RM.lit.visible = spot.visible = false;
  }
  await wait(120);
  await fade(0);
  setBusy(0);
  if (r.enter) await scene(r.enter);
}
async function ending(k) {
  setBusy(1);
  const e = [END[k][0], [...END[k][1]]];
  if (['wolski', 'swiadek', 'lena'].includes(k) && (G.f.wera0 || G.f.wera1))
    e[1].splice(-1, 0, G.f.weraWin && k != 'lena' ? DOPISEK_WERA.zatrzymana : DOPISEK_WERA.wyjechala);
  try {
    localStorage[KEY + '-e'] = JSON.stringify([...new Set([...ends(), k])]);
    localStorage.removeItem(KEY);
  } catch (x) {}
  await fade(1);
  closeDlg();
  snd.ending(k);
  const s = $('#end');
  s.innerHTML = `<h2></h2><p></p><div class="bar"></div>`;
  s.children[0].textContent = e[0];
  s.classList.add('on');
  if (GL.on) {
    GL.say('I', e[0]);
    await GL.done();
  }
  $('#fade').style.opacity = 0;
  for (const t of e[1]) {
    await new Promise((r) => {
      s.children[1].textContent = t;
      GL.say('-', t);
      s.querySelector('.op')?.remove();
      setTimeout(() => btn(s, 'Dalej', 'go', r), window.FAST ? 0 : 900);
    });
  }
  s.children[1].textContent = e[1].at(-1);
  s.children[2].textContent = `Zakończenie ${Object.keys(END).indexOf(k) + 1} z ${Object.keys(END).length}. Odkryte: ${ends().length}. Dowody: ${G.clues.size} z ${Object.keys(CL).length}, wnioski: ${G.ded.size} z ${DED.length}.`;
  s.querySelector('.op').remove();
  window.ENDED = k;
  btn(s, 'Zacznij od nowa', 'go', () => location.reload());
}
