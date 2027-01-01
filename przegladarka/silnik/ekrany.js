// ── ekrany ──
const open = (id) => {
    setBusy(1);
    $('#' + id).classList.add('on');
    snd.paper();
  },
  shut = (id) => {
    if (!$('#' + id).classList.contains('on')) return;
    $('#' + id).classList.remove('on');
    setBusy(0);
  };
document.querySelectorAll('.scr [data-c]').forEach(
  (b) =>
    (b.onclick = () => {
      const s = b.closest('.scr').id;
      shut(s);
      snd.click();
      if (s == 'pick') pickR?.(null);
    }),
);
const cardH = (k, c = '') => `<button class="card ${c}" data-k="${k}"><img src="${A.clue[k]}" alt="">${CL[k][0]}</button>`;
let pickR = null;
function pickClue(t) {
  return new Promise((r) => {
    pickR = r;
    $('#pick h2').textContent = t;
    const b = $('#pick .body');
    b.innerHTML = `<div class="grid">${[...G.clues].map((k) => cardH(k)).join('')}</div>`;
    b.querySelectorAll('.card').forEach(
      (c) =>
        (c.onclick = () => {
          shut('pick');
          pickR = null;
          r(c.dataset.k);
        }),
    );
    open('pick');
  });
}
// obraz rzeczy, która nie jest dowodem: zdjęcie na ścianie, widok z okna. Opowiada o niej rozmowa zaraz po nim
const widok = (k, tytul) => zoom(k, '', tytul);
function zoom(k, cap, tytul) {
  return new Promise((r) => {
    setBusy(1);
    $('#zoom img').src = A.clue[k];
    const Z = tytul ? [tytul, ''] : CL[k] || ['Obrys kredą', ''];
    $('#zoom h3').textContent = Z[0];
    $('#zoom p').textContent = cap || Z[1];
    $('#zoom').classList.add('on');
    if (!tytul && (!cap || cap == Z[1])) {
      GL.say('I', Z[0]);
      Z[1] && GL.add('I', Z[1]);
    }
    $('#zoom .go').onclick = () => {
      GL.stop();
      $('#zoom').classList.remove('on');
      setBusy(0);
      snd.click();
      r();
    };
  });
}
async function give(k, cap) {
  const nw = !G.clues.has(k);
  G.clues.add(k);
  if (nw) {
    snd.found();
    G.new = 1;
  }
  await zoom(k, cap);
  if (nw) {
    toast('Nowy dowód: ' + CL[k][0]);
    refresh();
    save();
  }
}
let sel = [];
function drawBoard() {
  const b = $('#board .body');
  b.innerHTML = `<svg id="str"></svg><div class="grid">${Object.keys(CL)
    .map((k) => (G.clues.has(k) ? cardH(k, sel.includes(k) ? 'sel' : '') : '<div class="card q">?</div>'))
    .join('')}</div><div class="ded">${
    DED.filter((d) => G.ded.has(d.id))
      .map((d) => `<div><b>${d.n}</b>${d.t}</div>`)
      .join('') || '<div><b>Brak wniosków</b>Wybierz dwa dowody, które do siebie pasują albo sobie przeczą, i naciśnij „Połącz”.</div>'
  }</div>`;
  b.querySelectorAll('.card[data-k]').forEach(
    (c) =>
      (c.onclick = () => {
        const k = c.dataset.k;
        sel = sel.includes(k) ? sel.filter((x) => x != k) : [...sel, k].slice(-2);
        snd.click();
        b.querySelectorAll('.card[data-k]').forEach((q) => q.classList.toggle('sel', sel.includes(q.dataset.k)));
      }),
  );
  requestAnimationFrame(() => {
    const s = $('#str');
    s.setAttribute('width', b.clientWidth);
    s.setAttribute('height', b.scrollHeight);
    const c = (k) => {
      const e = b.querySelector(`[data-k=${k}]`);
      let x = e.offsetWidth / 2,
        y = 0,
        o = e;
      while (o && o != b) {
        x += o.offsetLeft;
        y += o.offsetTop;
        o = o.offsetParent;
      }
      return [x, y];
    };
    s.innerHTML = DED.filter((d) => G.ded.has(d.id))
      .map((d) => {
        const [a, e] = d.k.map(c);
        return `<path d="M${a}Q${(a[0] + e[0]) / 2} ${(a[1] + e[1]) / 2 + 26} ${e}" stroke="#b3221c" stroke-width="2.5" fill="none"/>`;
      })
      .join('');
  });
}
$('#bB').onclick = () => {
  sel = [];
  $('#bB').classList.remove('new');
  open('board');
  drawBoard();
};
$('#bJ').onclick = async () => {
  if (sel.length < 2) {
    toast('Najpierw wybierz dwa dowody');
    GL.say('I', 'Najpierw wybierz dwa dowody');
    return;
  }
  const d = DED.find((d) => sel.every((k) => d.k.includes(k)));
  if (!d || G.ded.has(d.id)) {
    snd.bad();
    toast(d ? 'To już ustaliłem' : 'Nie widzę tu związku');
    GL.say('I', d ? 'To już ustaliłem' : 'Nie widzę tu związku');
    sel = [];
    drawBoard();
    return;
  }
  G.ded.add(d.id);
  snd.link();
  sel = [];
  drawBoard();
  $('#board .body').scrollTo({ top: 9e4, behavior: 'smooth' });
  toast('Nowy wniosek: ' + d.n);
  GL.say('I', 'Nowy wniosek: ' + d.n);
  GL.add('I', d.t);
  save();
  G.pend = d.id;
  if (d.auto) {
    await wait(1500);
    shut('board');
    await runPend();
  }
};
async function runPend() {
  const d = DED.find((x) => x.id == G.pend);
  G.pend = null;
  if (d?.run) await scene(d.run);
  else refresh();
}
document.querySelector('#board [data-c]').addEventListener('click', () => {
  if (G.pend) runPend();
});
function notes(t = 'd') {
  document.querySelectorAll('.tabs button').forEach((b) => b.classList.toggle('on', b.dataset.t == t));
  const b = $('#notes .body');
  if (t == 'd') {
    b.innerHTML = G.clues.size
      ? `<div class="grid">${[...G.clues].map((k) => cardH(k)).join('')}</div>`
      : '<div class="note"><p>Nic tu jeszcze nie ma. Rozejrzyj się po biurze.</p></div>';
    b.querySelectorAll('.card').forEach((c) => (c.onclick = () => zoom(c.dataset.k)));
  } else if (t == 'o')
    b.innerHTML = `<div class="note">${PEOPLE.filter((p) => p.if())
      .map((p) => `<div class="pers"><img src="${A.por[p.id]}" alt=""><div><b>${p.n}</b><p>${p.t()}</p></div></div>`)
      .join('')}</div>`;
  else {
    GL.say('I', 'Teraz: ' + goal());
    b.innerHTML = `<div class="note"><div><p class="now">Teraz: ${goal()}</p></div>${LOG.filter((l) => l[0]())
      .map((l) => `<p>${l[1]}</p>`)
      .join(
        '',
      )}<p class="sm">Dowody: ${G.clues.size} z ${Object.keys(CL).length}. Wnioski: ${G.ded.size} z ${DED.length}. Odkryte zakończenia: ${ends().length} z ${Object.keys(END).length}.</p></div>`;
  }
  b.scrollTop = 0;
}
document.querySelectorAll('.tabs button').forEach(
  (b) =>
    (b.onclick = () => {
      snd.click();
      notes(b.dataset.t);
    }),
);
$('#bN').onclick = () => {
  $('#bN').classList.remove('new');
  open('notes');
  notes();
};
$('#bM').onclick = () => {
  $('#bM').classList.remove('new');
  mapa('Dokąd teraz?', Object.keys(ROOMS));
};
// samochodem jedzie się tylko tam, dokąd nie dojdzie się pieszo z Nadbrzeżnej
const DOJAZD = ['biuro', 'lab', 'komisariat', 'sadowa', 'willa', 'cmentarz'];
const samochod = () =>
  mapa(
    'Dokąd jedziemy?',
    DOJAZD.filter((k) => ROOMS[k].open()),
  );
function mapa(tytul, lista) {
  open('map');
  $('#map h2').textContent = tytul;
  const b = $('#map .body');
  b.innerHTML = `<div class="loc">${lista
    .map((k) => [k, ROOMS[k]])
    .map(([k, r]) => {
      const o = r.open(),
        h = r.hint?.();
      return `<button data-k="${k}" ${o ? '' : 'disabled'}><img src="${A.th[k]}" alt=""><span>${o ? r.n : 'Miejsce jeszcze nieznane'}${k == G.room ? '<small>Tu jesteś</small>' : o && h ? `<small>${h}</small>` : ''}</span></button>`;
    })
    .join('')}</div>`;
  b.querySelectorAll('button').forEach(
    (q) =>
      (q.onclick = async () => {
        shut('map');
        if (q.dataset.k != G.room) await go(q.dataset.k);
      }),
  );
}
document.querySelectorAll('[data-glos]').forEach(
  (b) =>
    (b.onclick = (e) => {
      e.stopPropagation();
      GL.set(!GL.on);
    }),
);
GL.on || document.querySelectorAll('[data-glos]').forEach((b) => b.classList.add('off'));
$('#bS').onclick = () => {
  const m = snd.mute();
  $('#bS').classList.toggle('off', m);
};
