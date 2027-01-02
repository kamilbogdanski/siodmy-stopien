// ── rozmowa ──
let skip = null;
function typer(el, t) {
  el.textContent = '';
  let i = 0;
  return new Promise((r) => {
    const n = [...t];
    const s = () => {
      i += window.FAST ? 999 : 2;
      el.textContent = n.slice(0, i).join('');
      if (i < n.length) h = setTimeout(s, 22);
      else {
        skip = null;
        r();
      }
    };
    let h = setTimeout(s, 0);
    skip = () => {
      clearTimeout(h);
      el.textContent = t;
      skip = null;
      r();
    };
  });
}
$('#pan').addEventListener('click', (e) => {
  if (e.target.closest('.op')) return;
  if (skip) skip();
  else $('#ch>.go')?.click();
});
function panel(on, w) {
  dlgOn = on;
  $('#dlg').classList.toggle('on', !!on);
  if (!on) {
    $('#por').classList.add('off');
    PORTRET.schowaj();
    FIGS.forEach((f) => (f.say = 0));
  }
}
async function say(w, t, o = {}) {
  const [n, p] = NM[w];
  setBusy(1);
  panel(1);
  $('#who').textContent = o.name ?? n;
  const po = $('#por');
  if (p) PORTRET.pokaz(p);
  po.classList.toggle('off', !p);
  $('#dlg').classList.toggle('p', !!p);
  const x = $('#txt');
  x.classList.toggle('vo', w == '-');
  $('#ch').innerHTML = '';
  if (!GL.on) snd.talk(w);
  if (!o.cicho) GL.say(w, t);
  if (p) PORTRET.mow(w, t);
  else PORTRET.schowaj();
  const spk = npcs.find((q) => q.id == p)?.f;
  focus = spk ? spk.o.position : null;
  FIGS.forEach((f) => (f.say = f == (spk || (p == 'tomasz' ? hero : 0)) ? 1 : 0));
  await typer(x, t);
  if (!o.keep) {
    await new Promise((r) => btn($('#ch'), o.go || 'Dalej', 'go', r));
    $('#ch').innerHTML = '';
  }
  setBusy(0);
}
const btn = (el, t, c, f) => {
  const b = document.createElement('button');
  b.className = 'op ' + c;
  b.textContent = t;
  b.onclick = () => {
    GL.stop();
    snd.click();
    f();
  };
  el.append(b);
  return b;
};
const closeDlg = () => {
  panel(0);
  focus = null;
  $('#pat').innerHTML = '';
  $('#pat').className = '';
};
async function talk(s) {
  for (const l of s.trim().split('\n')) {
    const m = l.trim().match(/^([A-Z-]):?\s+(.*)$/);
    if (m) await say(m[1], m[2]);
  }
}
async function choose(L, w, t) {
  setBusy(1);
  if (t) {
    setBusy(0);
    await say(w || '-', t, { keep: 1 });
    setBusy(1);
  }
  panel(1);
  const r = await new Promise((r) => {
    $('#ch').innerHTML = '';
    L.filter(Boolean).forEach(([t, v, c]) => btn($('#ch'), t, c || '', () => r(v)));
    if (GL.on && !$('#ch').matches(':empty')) [...$('#ch').children].forEach((b) => GL.add('I', b.textContent, 2, 260));
  });
  $('#ch').innerHTML = '';
  setBusy(0);
  return r;
}
const scene = async (f) => {
  setBusy(1);
  try {
    await f();
  } finally {
    closeDlg();
    setBusy(0);
    focus = null;
    refresh();
    save();
  }
};
// przesłuchanie: zeznania, nacisk, dowody
async function interro(id, w, L, stop) {
  let i = 0,
    pt = 3,
    r = null;
  setBusy(1);
  const pats = () => {
    const e = $('#pat');
    e.className = 'on';
    if (!e.firstChild) e.innerHTML = '<i style="width:92px"></i>';
    e.setAttribute('role', 'img');
    e.setAttribute('aria-label', `Cierpliwość: ${pt} z 3`);
    e.firstChild.style.width = [24, 46, 69, 92][pt] + 'px';
  };
  while (r == null) {
    pats();
    const s = L.filter((q) => !q.if || q.if());
    i = (i + s.length) % s.length;
    const q = s[i];
    setBusy(0);
    await say(w, q.t, { keep: 1 });
    setBusy(1);
    const a = await new Promise((z) => {
      const c = $('#ch');
      c.innerHTML = '';
      const x = document.createElement('div');
      x.className = 'row';
      c.append(x);
      btn(x, 'Dopytaj', '', () => z('p'));
      btn(x, 'Pokaż dowód', 'am', () => z('e'));
      const y = document.createElement('div');
      y.className = 'row';
      c.append(y);
      btn(y, 'Skończ rozmowę', '', () => z('x'));
      btn(y, `Dalej (${i + 1}/${s.length})`, '', () => z('n'));
    });
    $('#ch').innerHTML = '';
    if (a == 'n') i++;
    else if (a == 'x') r = 'x';
    else if (a == 'p') {
      await talk(q.p || `${w}: Nic więcej o tym nie wiem.`);
      if (q.pf) q.pf();
    } else {
      const e = await pickClue('Który dowód pokazać?');
      if (e) {
        if (q.e?.[e]) {
          snd.hitc();
          await q.e[e]();
          if (stop()) r = 'ok';
        } else {
          pt--;
          pats();
          snd.bad();
          await talk(q.bad || `${w}: A co to ma wspólnego?\n-: Zły trop. Jeszcze kilka takich pytań i skończymy rozmowę.`);
          if (pt <= 0) r = 'out';
        }
      }
    }
  }
  $('#pat').innerHTML = '';
  $('#pat').className = '';
  setBusy(0);
  return r;
}
