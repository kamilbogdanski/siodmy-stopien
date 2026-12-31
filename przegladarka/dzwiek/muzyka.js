const snd = (() => {
  let pg = 0,
    c,
    out,
    rev,
    nz,
    mus,
    rg,
    rf,
    hum,
    mu = false,
    room = 'biuro',
    bar = 0,
    tn = 0,
    end = null;
  const mtf = (m) => 440 * 2 ** ((m - 69) / 12);
  const env = (g, t, a, v, d) => {
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(v, t + a);
    g.gain.exponentialRampToValueAtTime(0.0001, t + a + d);
  };
  const con = (g, w = 0.3, d = out) => {
    g.connect(d);
    if (w) {
      const x = c.createGain();
      x.gain.value = w;
      g.connect(x);
      x.connect(rev);
    }
  };
  const tone = (f, { t = c?.currentTime, ty = 'sine', v = 0.1, a = 0.005, d = 0.3, to, w = 0.3, dst } = {}) => {
    if (!c) return;
    const o = c.createOscillator(),
      g = c.createGain();
    o.type = ty;
    o.frequency.setValueAtTime(f, t);
    if (to) o.frequency.exponentialRampToValueAtTime(to, t + a + d);
    env(g, t, a, v, d);
    o.connect(g);
    con(g, w, dst);
    o.start(t);
    o.stop(t + a + d + 0.05);
    return o;
  };
  const noise = ({ t = c?.currentTime, f = 800, to, q = 1, v = 0.1, a = 0.004, d = 0.2, ty = 'bandpass', w = 0.2, dst } = {}) => {
    if (!c) return;
    const s = c.createBufferSource(),
      b = c.createBiquadFilter(),
      g = c.createGain();
    s.buffer = nz;
    s.loop = true;
    b.type = ty;
    b.Q.value = q;
    b.frequency.setValueAtTime(f, t);
    if (to) b.frequency.exponentialRampToValueAtTime(to, t + a + d);
    env(g, t, a, v, d);
    s.connect(b);
    b.connect(g);
    con(g, w, dst);
    s.start(t, Math.random() * 2);
    s.stop(t + a + d + 0.05);
  };
  const bass = (m, t, d) => {
    tone(mtf(m), { t, ty: 'triangle', v: 0.17, a: 0.012, d, w: 0.08, dst: mus });
    tone(mtf(m + 12), { t, ty: 'sawtooth', v: 0.055, a: 0.004, d: d * 0.5, w: 0.05, dst: mus });
    tone(mtf(m + 24), { t, v: 0.09, a: 0.004, d: 0.3, w: 0.05, dst: mus });
  };
  const keys = (ms, t, d, v = 0.085) =>
    ms.forEach((m, i) => {
      const s = t + i * 0.022;
      tone(mtf(m), { t: s, v, a: 0.008, d, w: 0.5, dst: mus });
      tone(mtf(m) * 2, { t: s, v: v * 0.75, a: 0.006, d: d * 0.6, w: 0.5, dst: mus });
      tone(mtf(m) * 4.01, { t: s, v: v * 0.3, a: 0.003, d: 0.5, w: 0.4, dst: mus });
    });
  const horn = (m, t, d, v = 0.17) => {
    const o = c.createOscillator(),
      o2 = c.createOscillator(),
      f = c.createBiquadFilter(),
      g = c.createGain(),
      l = c.createOscillator(),
      lg = c.createGain();
    o.type = 'sawtooth';
    o2.type = 'square';
    o.frequency.setValueAtTime(mtf(m) * 0.965, t);
    o.frequency.exponentialRampToValueAtTime(mtf(m), t + 0.13);
    o2.frequency.value = mtf(m) * 1.002;
    const g2 = c.createGain();
    g2.gain.value = 0.2;
    l.frequency.value = 5.2;
    lg.gain.setValueAtTime(0, t);
    lg.gain.linearRampToValueAtTime(mtf(m) * 0.011, t + d * 0.7);
    l.connect(lg);
    lg.connect(o.frequency);
    lg.connect(o2.frequency);
    f.type = 'bandpass';
    f.Q.value = 1.1;
    f.frequency.setValueAtTime(700, t);
    f.frequency.linearRampToValueAtTime(1500, t + d * 0.4);
    f.frequency.linearRampToValueAtTime(800, t + d);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(v, t + 0.09);
    g.gain.setValueAtTime(v, t + d * 0.7);
    g.gain.exponentialRampToValueAtTime(0.0001, t + d + 0.35);
    o.connect(f);
    o2.connect(g2);
    g2.connect(f);
    f.connect(g);
    con(g, 0.75, mus);
    for (const x of [o, o2, l]) {
      x.start(t);
      x.stop(t + d + 0.4);
    }
  };
  const CH = [
    [38, [60, 64, 65, 69]],
    [34, [60, 62, 65, 69]],
    [43, [59, 65, 69, 74]],
    [45, [61, 65, 67, 70]],
    [38, [60, 64, 65, 69]],
    [41, [60, 64, 67, 69]],
    [40, [58, 62, 67, 70]],
    [45, [61, 64, 67, 72]],
  ];
  const MEL = [
    [
      [1, 74, 1.4],
      [2.6, 72, 0.5],
      [3.2, 69, 1.4],
    ],
    [[1.5, 70, 1.6]],
    [],
    [
      [0.5, 73, 0.6],
      [1.2, 76, 0.5],
      [2, 74, 1.8],
    ],
    [],
    [
      [1, 77, 1],
      [2.2, 76, 0.5],
      [2.8, 72, 1.4],
    ],
    [[1, 74, 2]],
    [
      [2, 69, 0.6],
      [2.8, 73, 1.2],
    ],
  ];
  const BPM = { biuro: 62, ulica: 66, bar: 84, m14: 58, schody: 52, lab: 56, komisariat: 60, sadowa: 54, willa: 70, cmentarz: 50 };
  let kino = 0;
  function sched() {
    if (!c) return;
    if (kino) {
      tn = c.currentTime + 0.4;
      return;
    }
    while (tn < c.currentTime + 1.4) {
      const b = 60 / BPM[room],
        i = bar % 8,
        [r, k] = CH[i],
        t = tn,
        lab = room == 'lab',
        st = room == 'schody';
      if (lab) {
        keys(k, t, b * 4, 0.07);
        tone(mtf(r + 24) * 1.005, { t, ty: 'sawtooth', v: 0.02, a: 1.4, d: b * 3, w: 0.7, dst: mus });
        [0, 1.5, 2.5].forEach((q, j) => tone(mtf(k[(j + bar) % 4] + 12), { t: t + q * b, v: 0.1, a: 0.003, d: 1.1, w: 0.9, dst: mus }));
        bass(r, t, b * 2);
      } else {
        const n = [r, r + 7, r + (i % 2 ? 10 : 12), CH[(i + 1) % 8][0] + (Math.random() < 0.5 ? 1 : -1)];
        (st ? [0, 2] : [0, 1, 2, 3]).forEach((q) => bass(n[q], t + q * b, b * 0.95));
        keys(k, t + (bar % 2 ? b * 0.66 : 0), b * 2.6);
        if (bar % 2) keys(k, t + b * 2.66, b * 0.6, 0.055);
        if (!st)
          [0, 1, 1.66, 2, 3, 3.66].forEach((q) =>
            noise({ t: t + q * b, f: q % 1 ? 7000 : 4200, q: 0.6, v: q % 1 ? 0.03 : 0.05, a: 0.03, d: 0.16, w: 0.1, dst: mus }),
          );
        const ph = ((bar / 8) | 0) % 3;
        if (ph != 2 || st) MEL[i].forEach(([q, m, d]) => horn(m - (ph == 1 ? 0 : 0), t + q * b, d * b, st ? 0.13 : 0.18));
        else if (i % 2 == 0)
          [0, 0.66, 1.66].forEach((q, j) => tone(mtf(k[3 - j] + 12), { t: t + (1 + q) * b, v: 0.11, a: 0.003, d: 1.2, w: 0.6, dst: mus }));
      }
      tn += b * 4;
      bar++;
    }
  }
  const RA = { biuro: [0.045, 900], ulica: [0.12, 2600], bar: [0.018, 600], m14: [0.045, 900], schody: [0.05, 1100], lab: [0, 500], komisariat: [0.04, 850], sadowa: [0.045, 900], willa: [0.025, 700], cmentarz: [0.12, 2600] };
  return {
    init() {
      if (c) return;
      c = new (window.AudioContext || webkitAudioContext)();
      const cp = c.createDynamicsCompressor();
      cp.threshold.value = -14;
      cp.ratio.value = 3;
      out = c.createGain();
      out.gain.value = 1.5;
      out.connect(cp);
      cp.connect(c.destination);
      const n = c.sampleRate * 3;
      nz = c.createBuffer(1, n, c.sampleRate);
      const d = nz.getChannelData(0);
      for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
      const ir = c.createBuffer(2, c.sampleRate * 2.6, c.sampleRate);
      for (let h = 0; h < 2; h++) {
        const x = ir.getChannelData(h);
        for (let i = 0; i < x.length; i++) x[i] = (Math.random() * 2 - 1) * (1 - i / x.length) ** 2.8;
      }
      rev = c.createConvolver();
      rev.buffer = ir;
      const rgn = c.createGain();
      rgn.gain.value = 0.5;
      rev.connect(rgn);
      rgn.connect(out);
      mus = c.createGain();
      mus.gain.value = 0;
      mus.gain.linearRampToValueAtTime(0.95, c.currentTime + 3);
      mus.connect(out);
      const s = c.createBufferSource();
      s.buffer = nz;
      s.loop = true;
      rf = c.createBiquadFilter();
      rf.type = 'lowpass';
      rf.frequency.value = 900;
      rg = c.createGain();
      rg.gain.value = 0;
      s.connect(rf);
      rf.connect(rg);
      rg.connect(out);
      s.start();
      hum = c.createOscillator();
      hum.type = 'sawtooth';
      hum.frequency.value = 100;
      const hf = c.createBiquadFilter();
      hf.type = 'bandpass';
      hf.frequency.value = 400;
      const hg = c.createGain();
      hg.gain.value = 0.006;
      hum.connect(hf);
      hf.connect(hg);
      hg.connect(out);
      hum.start();
      tn = c.currentTime + 0.3;
      setInterval(sched, 300);
      document.addEventListener('visibilitychange', () => {
        document.hidden ? c.suspend() : c.resume();
      });
    },
    room(r) {
      room = r;
      if (!c) return;
      rg.gain.setTargetAtTime(RA[r][0], c.currentTime, 0.6);
      rf.frequency.setTargetAtTime(RA[r][1], c.currentTime, 0.6);
    },
    step(r) {
      noise({ f: r == 'ulica' || r == 'cmentarz' ? 1500 : r == 'lab' ? 900 : 480, q: 1.2, v: 0.07, d: 0.07, w: 0.25 });
      tone(95, { v: 0.09, d: 0.06, to: 55, w: 0.15 });
    },
    click() {
      tone(1300, { v: 0.035, d: 0.05, w: 0.1 });
    },
    nuta(m) {
      if (c) tone(mtf(m), { t: c.currentTime, v: 0.16, a: 0.004, d: 1.8, w: 0.8 });
    },
    paper() {
      noise({ f: 3000, q: 0.5, v: 0.06, a: 0.03, d: 0.2 });
    },
    door() {
      noise({ f: 320, v: 0.16, d: 0.3, to: 120 });
      tone(70, { v: 0.25, d: 0.3, to: 42 });
    },
    found() {
      [74, 77, 81].forEach((m, i) => c && tone(mtf(m), { t: c.currentTime + i * 0.09, v: 0.09, d: 0.9, w: 0.8 }));
    },
    link() {
      if (!c) return;
      [62, 69, 74, 81].forEach((m, i) => tone(mtf(m), { t: c.currentTime + i * 0.07, v: 0.1, d: 1.3, w: 0.9 }));
      noise({ f: 2400, to: 500, v: 0.08, d: 0.3 });
    },
    hitc() {
      if (!c) return;
      tone(mtf(38), { ty: 'sawtooth', v: 0.12, d: 1.1 });
      horn(74, c.currentTime, 0.8, 0.09);
      horn(77, c.currentTime, 0.8, 0.07);
    },
    bad() {
      tone(150, { ty: 'triangle', v: 0.16, d: 0.3, to: 95 });
    },
    talk(w) {
      const f = { T: 150, N: 230, M: 135, L: 270, B: 95, H: 125, K: 110, G: 150, W: 215 }[w];
      if (!f || !c) return;
      for (let i = 0; i < 4; i++)
        tone(f * (1 + Math.random() * 0.14), { t: c.currentTime + i * 0.075, ty: 'triangle', v: 0.035, d: 0.05, w: 0.15 });
    },
    ring() {
      if (c)
        [0, 0.45].forEach((q) => {
          for (let i = 0; i < 9; i++) tone(i % 2 ? 1180 : 940, { t: c.currentTime + q + i * 0.035, v: 0.07, d: 0.05, w: 0.4 });
        });
    },
    power() {
      noise({ f: 1800, to: 120, v: 0.3, d: 0.35 });
      tone(58, { v: 0.4, d: 1.4, to: 30 });
    },
    thud() {
      tone(80, { v: 0.5, d: 0.5, to: 32 });
      noise({ f: 300, v: 0.3, d: 0.25 });
    },
    heart() {
      if (c) [0, 0.24].forEach((q) => tone(62, { t: c.currentTime + q, v: 0.3, d: 0.16, to: 40, w: 0.1 }));
    },
    cine(k) {
      if (!c) return;
      const t = c.currentTime,
        pad = (ms, d, v) =>
          ms.forEach((m) => {
            tone(mtf(m), { t, ty: 'sawtooth', v: v * 0.5, a: d * 0.45, d: d * 0.55, w: 0.9 });
            tone(mtf(m) * 1.004, { t, ty: 'triangle', v, a: d * 0.4, d: d * 0.6, w: 0.9 });
          });
      if (k == 'start') {
        kino = 1;
        mus.gain.setTargetAtTime(0.0001, t, 0.3);
        rf.frequency.setTargetAtTime(2400, t, 0.3);
        rg.gain.setTargetAtTime(0.1, t, 0.8);
        pad([38, 45, 57, 60, 65], 11, 0.035);
      }
      if (k == 'tuby') {
        pad([33, 45, 52, 57, 64], 17, 0.034);
        [0, 4.2, 8.6, 12.9].forEach((q, i) => tone(mtf([76, 81, 79, 84][i]), { t: t + 1 + q, v: 0.05, a: 0.004, d: 2.6, w: 1 }));
      }
      if (k == 'sprawa') {
        pad([34, 46, 53, 58, 62], 12, 0.032);
        horn(62, t + 4.9, 2, 0.06);
      }
      if (k == 'dzis') {
        pad([38, 45, 53, 60, 64], 15, 0.03);
        horn(69, t + 1.2, 1.6, 0.07);
        horn(65, t + 3.1, 1.2, 0.06);
        horn(62, t + 4.6, 2.4, 0.07);
      }
      if (k == 'end') {
        kino = 0;
        bar = 0;
        tn = t + 0.5;
        room = 'biuro';
        mus.gain.cancelScheduledValues(t);
        mus.gain.setTargetAtTime(0.95, t, 1.2);
        rf.frequency.setTargetAtTime(900, t, 0.8);
        rg.gain.setTargetAtTime(0.045, t, 0.8);
      }
      if (k == 'dial') {
        [0, 0.62, 1.05].forEach((q, i) => {
          for (let j = 0; j < 5 - i; j++) noise({ t: t + q + j * 0.055, f: 2600, q: 3, v: 0.05, d: 0.03, w: 0.3 });
        });
        horn(69, t + 3, 2.2, 0.07);
        pad([34, 53, 58, 62], 8, 0.035);
      }
      if (k == 'thunder') {
        noise({ f: 160, to: 60, q: 0.5, v: 0.5, a: 0.05, d: 2.6, ty: 'lowpass', w: 0.6 });
        noise({ f: 900, to: 200, v: 0.12, a: 0.01, d: 0.9, w: 0.6 });
      }
      if (k == 'creak') {
        const o = c.createOscillator(),
          f = c.createBiquadFilter(),
          g = c.createGain();
        o.type = 'sawtooth';
        o.frequency.setValueAtTime(74, t);
        [96, 82, 118, 101, 140, 120].forEach((q, i) => o.frequency.linearRampToValueAtTime(q, t + 0.07 * (i + 1)));
        f.type = 'bandpass';
        f.Q.value = 7;
        f.frequency.setValueAtTime(900, t);
        f.frequency.linearRampToValueAtTime(1700, t + 0.45);
        env(g, t, 0.04, 0.34, 0.5);
        o.connect(f);
        f.connect(g);
        con(g, 0.6);
        o.start(t);
        o.stop(t + 0.7);
      }
      if (k == 'photo') {
        noise({ f: 4200, q: 0.6, v: 0.16, d: 0.05, w: 0.4 });
        tone(5200, { t: t + 0.05, v: 0.02, a: 0.02, d: 1.1, to: 9000, w: 0.3 });
        noise({ t: t + 0.12, f: 1800, v: 0.08, d: 0.06, w: 0.4 });
      }
      if (k == 'lighter') {
        noise({ f: 3800, q: 0.8, v: 0.16, d: 0.04, w: 0.3 });
        noise({ t: t + 0.14, f: 5200, q: 0.7, v: 0.2, d: 0.09, w: 0.3 });
        noise({ t: t + 0.2, f: 900, q: 0.6, v: 0.07, a: 0.05, d: 0.9, w: 0.3 });
      }
      if (k == 'sting') {
        tone(mtf(26), { ty: 'sawtooth', v: 0.2, a: 0.01, d: 3.4, w: 0.6 });
        noise({ f: 200, v: 0.35, d: 0.4 });
        pad([50, 57, 60, 65, 69], 5, 0.05);
        horn(74, t + 0.15, 1.1, 0.13);
        horn(77, t + 1.5, 0.5, 0.11);
        horn(76, t + 2.1, 2.2, 0.13);
      }
    },
    ending() {
      if (c) {
        room = 'schody';
        bar = 0;
      }
    },
    mute() {
      mu = !mu;
      if (c) out.gain.setTargetAtTime(mu ? 0 : pg ? 0.6 : 1.5, c.currentTime, 0.05);
      return mu;
    },
    // muzyka i deszcz cichną, kiedy ktoś mówi
    podGlosem(v) {
      if (pg == v) return;
      pg = v;
      if (c && !mu) out.gain.setTargetAtTime(v ? 0.6 : 1.5, c.currentTime, v ? 0.08 : 0.5);
    },
    get ok() {
      return !!c;
    },
  };
})();
