// ── lektor: nagrane głosy postaci, włączane w menu, przyciskiem albo klawiszem G ──
const GL = (() => {
  let on = false,
    ac,
    glo,
    q = [],
    cur = null,
    main = 0,
    rs = [];
  const B = {},
    P = {},
    IX = A.glos || { ix: {}, n: 0 };
  try {
    on = localStorage['siodmy-glos'] == '1';
  } catch (e) {}
  const V = { T: 't', '-': 't', G: 'g', K: 'k', H: 'h', B: 'b', M: 'm', N: 'n', L: 'l', W: 'w', P: 'p', I: 'i' };
  const key = (w, t) => {
    let a = 0x811c9dc5,
      b = 0x1b873593;
    for (const c of V[w] + '|' + t.replace(/\s+/g, ' ').trim()) {
      const k = c.codePointAt(0);
      a = Math.imul(a ^ k, 16777619) >>> 0;
      b = Math.imul(b ^ k, 2246822519) >>> 0;
      b = (b ^ (b >>> 13)) >>> 0;
    }
    return a.toString(36) + b.toString(36).slice(0, 3);
  };
  const init = () => {
    if (!ac) {
      ac = new (window.AudioContext || window.webkitAudioContext)();
      // głośnik lektora: wzmocnienie, ogranicznik i lekki pogłos pokoju
      glo = ac.createGain();
      glo.gain.value = 1.2;
      const l = ac.createDynamicsCompressor();
      l.threshold.value = -6;
      l.ratio.value = 12;
      l.attack.value = 0.002;
      l.release.value = 0.12;
      glo.connect(l);
      l.connect(ac.destination);
      const n = (ac.sampleRate * 0.5) | 0,
        ir = ac.createBuffer(2, n, ac.sampleRate);
      for (let h = 0; h < 2; h++) {
        const d = ir.getChannelData(h);
        for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 4;
      }
      const v = ac.createConvolver(),
        g = ac.createGain();
      v.buffer = ir;
      g.gain.value = 0.1;
      glo.connect(v);
      v.connect(g);
      g.connect(l);
    }
    if (ac.state != 'running') ac.resume();
  };
  window.GLOSY = (n, o) => {
    Object.assign(B, o);
    P[n]?.ok?.();
  };
  const pack = (n) =>
    P[n]?.p ||
    ((P[n] = {}),
    (P[n].p = new Promise((r) => {
      P[n].ok = () => r(1);
      const s = document.createElement('script');
      s.src = `glosy/g${n}.js`;
      s.onerror = () => {
        r(0);
      };
      document.head.append(s);
    })));
  const wszystkie = async () => {
    for (let i = 0; i < IX.n; i++) await pack(i);
  };
  async function buf(k) {
    const n = IX.ix[k];
    if (n == null) return null;
    if (!B[k]) await pack(n);
    let b = B[k];
    if (!b) return null;
    if (typeof b == 'string') {
      const s = atob(b),
        u = new Uint8Array(s.length);
      for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i);
      b = B[k] = await ac.decodeAudioData(u.buffer);
    }
    return b;
  }
  const miss = (window.GLOS_BRAK = new Set());
  function synt(t, ok) {
    const y = window.speechSynthesis;
    if (!y) return ok();
    const u = new SpeechSynthesisUtterance(t),
      v = y.getVoices().find((v) => /^pl/i.test(v.lang));
    if (!v) return ok();
    u.lang = 'pl-PL';
    u.voice = v;
    u.onend = u.onerror = ok;
    y.speak(u);
    return () => y.cancel();
  }
  async function next() {
    if (cur) return;
    const x = q.shift();
    if (!x) {
      main = 0;
      snd.podGlosem(0);
      const r = rs;
      rs = [];
      r.forEach((f) => f());
      return;
    }
    const me = (cur = { w: x.w, k: key(x.w, x.t) });
    main = x.m;
    const done = () => {
      if (cur !== me) return;
      cur = null;
      setTimeout(next, x.g || 60);
    };
    try {
      const b = await buf(key(x.w, x.t));
      if (cur !== me) return;
      if (!b) {
        me.stop = synt(x.t, done);
        return;
      }
      const s = ac.createBufferSource();
      s.buffer = b;
      s.connect(glo);
      snd.podGlosem(1);
      s.onended = done;
      me.stop = () => {
        s.onended = null;
        try {
          s.stop();
        } catch (e) {}
      };
      s.start();
      me.t0 = ac.currentTime;
    } catch (e) {
      done();
    }
  }
  const stop = () => {
    q = [];
    const c = cur;
    cur = null;
    main = 0;
    snd.podGlosem(0);
    c?.stop?.();
    const r = rs;
    rs = [];
    r.forEach((f) => f());
  };
  const add = (w, t, m = 1, g) => {
    if (!on || !t) return;
    init();
    if (IX.ix[key(w, t)] == null) miss.add(w + ' ' + t);
    q.push({ w, t, m, g });
    next();
  };
  const api = {
    get on() {
      return on;
    },
    key,
    stop,
    add,
    say(w, t) {
      if (!on) return;
      stop();
      add(w, t);
    },
    // podpowiedź: nazwa przycisku po najechaniu albo wybraniu klawiaturą
    hint(t, force) {
      if (!on || !t || (main == 1 && !force)) return;
      stop();
      add('I', t, 2);
    },
    // która kwestia leci i od ilu sekund (dla ust na portrecie)
    teraz: () => (cur?.t0 == null ? null : { w: cur.w, k: cur.k, t: ac.currentTime - cur.t0 }),
    done: () => (!on || (!cur && !q.length) ? Promise.resolve() : new Promise((r) => rs.push(r))),
    set(v) {
      on = v;
      try {
        localStorage['siodmy-glos'] = v ? '1' : '0';
      } catch (e) {}
      if (v) {
        init();
        add('I', 'Czytanie dialogów włączone.', 2);
        wszystkie();
      } else stop();
      document.querySelectorAll('[data-glos]').forEach((b) => {
        b.setAttribute('aria-pressed', on);
        b.classList.toggle('off', !on);
        const s = b.querySelector('small');
        if (s) s.textContent = on ? 'włączone' : 'wyłączone';
      });
    },
    start() {
      if (on) {
        init();
        wszystkie();
      }
    },
  };
  if (!IX.n) document.querySelectorAll('[data-glos]').forEach((b) => b.style.setProperty('display', 'none', 'important'));
  let last = null;
  const nm = (b) =>
    b.dataset.l ||
    b.getAttribute('aria-label') ||
    (b.firstElementChild?.tagName == 'SPAN' ? b.firstElementChild : b.firstChild)?.textContent ||
    b.textContent;
  const hov = (e, f) => {
    const b = e.target.closest?.('button');
    if (b === last && !f) return;
    last = b;
    if (b) api.hint(nm(b).trim(), f);
  };
  addEventListener('pointerover', (e) => {
    if (e.pointerType == 'mouse') hov(e);
  });
  addEventListener('focusin', (e) => {
    if (e.target.matches?.('button:focus-visible')) hov(e, 1);
  });
  addEventListener('keydown', (e) => {
    if (e.key.toLowerCase() == 'g' && !e.ctrlKey && !e.metaKey && !e.repeat) api.set(!on);
  });
  return api;
})();
