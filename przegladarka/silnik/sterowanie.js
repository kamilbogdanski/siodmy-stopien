// ── sterowanie ──
let dn = null,
  pts = new Map();
cv.addEventListener('pointerdown', (e) => {
  if (e.button > 0) return;
  pts.set(e.pointerId, [e.clientX, e.clientY]);
  dn = [e.clientX, e.clientY, performance.now(), pts.size > 1];
  try {
    cv.setPointerCapture(e.pointerId);
  } catch (x) {}
});
cv.addEventListener('pointermove', (e) => {
  const o = pts.get(e.pointerId);
  if (!o) return;
  if (pts.size == 2) {
    const [a, b] = [...pts.values()],
      d0 = Math.hypot(a[0] - b[0], a[1] - b[1]);
    o[0] = e.clientX;
    o[1] = e.clientY;
    const d1 = Math.hypot(a[0] - b[0], a[1] - b[1]);
    zoomK = clamp((zoomK * d0) / d1, 0.6, 1.8);
    dn && (dn[3] = 1);
    return;
  }
  if (dn && !dn[5] && (dn[3] || Math.hypot(e.clientX - dn[0], e.clientY - dn[1]) > 14)) {
    dn[3] = 1;
    const s = (cam.right * 2) / W;
    pan.x -= (e.clientX - o[0]) * s;
    pan.y += (e.clientY - o[1]) * s;
  }
  o[0] = e.clientX;
  o[1] = e.clientY;
});
const upp = (e) => {
  pts.delete(e.pointerId);
  const q = dn;
  dn = null;
  if (!q || busy || e.type != 'pointerup' || q[3] || q[5]) return;
  walkClick(q[0], q[1]);
};
cv.addEventListener('pointerup', upp);
cv.addEventListener('pointercancel', upp);
cv.addEventListener(
  'wheel',
  (e) => {
    zoomK = clamp(zoomK * (1 + e.deltaY * 0.001), 0.6, 1.8);
  },
  { passive: true },
);
addEventListener('keydown', (e) => {
  const k = e.key.toLowerCase();
  if (!G) return;
  keys[k] = 1;
  if (k == 'f' && !busy) setFlash(!flash);
  if ((k == 'enter' || k == ' ') && document.activeElement?.matches('button:focus-visible')) return;
  if (k == 'c' && !e.ctrlKey && !e.metaKey && !busy) {
    GL.say('I', r_n());
    GL.add('I', 'Teraz: ' + goal());
  }
  if ((k == 'enter' || k == ' ') && $('#zoom').classList.contains('on')) {
    $('#zoom .go').click();
    e.preventDefault();
  } else if ((k == 'enter' || k == ' ' || k == 'e') && !busy && near) {
    useHot(near);
    e.preventDefault();
  } else if ((k == 'enter' || k == ' ') && dlgOn && document.activeElement?.tagName != 'BUTTON') {
    $('#ch .go')?.click();
    e.preventDefault();
  }
  if (k >= '1' && k <= '9' && dlgOn) $('#ch').querySelectorAll('.op')[k - 1]?.click();
  if (k == 'escape') document.querySelectorAll('.scr.on [data-c]').forEach((b) => b.click());
});
addEventListener('keyup', (e) => (keys[e.key.toLowerCase()] = 0));
const r_n = () => ROOMS[G.room].n;
const setFlash = (v) => {
  flash = v;
  $('#bF').classList.toggle('on', v);
  snd.click();
};
$('#bF').onclick = () => setFlash(!flash);
const setBusy = (v) => {
  busy = Math.max(0, busy + (v ? 1 : -1));
  document.body.classList.toggle('busy', busy > 0);
  if (v) {
    path = [];
    after = null;
  }
};
const fade = async (v) => {
  $('#fade').style.opacity = v ? 1 : 0;
  await wait(620);
};
let tt;
const toast = (t) => {
  $('#toast').textContent = t;
  $('#toast').classList.add('on');
  clearTimeout(tt);
  tt = setTimeout(() => $('#toast').classList.remove('on'), 2600);
};
