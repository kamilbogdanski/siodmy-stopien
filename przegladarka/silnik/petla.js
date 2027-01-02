// ── pętla ──
const keys = {};
let last = performance.now(),
  tm = 0,
  W = 0,
  Hh = 0,
  vw = 100,
  px = [0, 0],
  near = null,
  snap = 1;
// telefony i tablety: do 2,3 mln pikseli. Komputery (DUZE w wnetrze.js): do 3,7 mln, czyli 2560 × 1440, z ostrzejszym tłem
const gest = () => Math.max(0.55, Math.min(devicePixelRatio || 1, 2, Math.sqrt((DUZE ? 3.7e6 : 2.3e6) / (W * Hh))) * (typeof prK == 'number' ? prK : 1));
function size() {
  W = innerWidth;
  Hh = innerHeight;
  R.setPixelRatio(gest());
  R.setSize(W, Hh, false);
  if ($('#grain').style.background) return;
  const c = document.createElement('canvas');
  c.width = c.height = 180;
  const x = c.getContext('2d'),
    d = x.createImageData(180, 180);
  for (let i = 0; i < d.data.length; i += 4) {
    const v = Math.random() * 2 - 1;
    d.data[i] = d.data[i + 1] = d.data[i + 2] = v > 0 ? 255 : 0;
    d.data[i + 3] = Math.abs(v) * (v > 0 ? 8 : 24);
  }
  x.putImageData(d, 0, 0);
  $('#grain').style.background = `url(${c.toDataURL()})`;
}
addEventListener('resize', size);
size();
const ground = (cx, cy) => {
  const nx = ((cx / W) * 2 - 1) * cam.right,
    ny = (1 - (cy / Hh) * 2) * cam.top;
  return look.clone().addScaledVector(UP, offY).addScaledVector(RT, nx).addScaledVector(UP, ny);
};
const rc = new T.Raycaster();
function hit(cx, cy) {
  const o = ground(cx, cy).addScaledVector(V, 400);
  rc.set(o, V.clone().negate());
  const h = rc.intersectObject(RM.pick)[0];
  return h && h.point;
}
const scr = (x, y, z) => {
  const v = new T.Vector3(x, y, z).sub(look).addScaledVector(UP, -offY);
  return [((v.dot(RT) / cam.right) * 0.5 + 0.5) * W, (0.5 - (v.dot(UP) / cam.top) * 0.5) * Hh];
};
const adiff = (x, y) => {
  const p = hero.o.position,
    a = Math.atan2(x - p.x, -(y - p.y)) - hero.ang;
  return Math.abs(Math.atan2(Math.sin(a), Math.cos(a)));
};
const hasLOS = (x, y, z) => {
  const p = hero.o.position,
    d = Math.hypot(x - p.x, y - p.y);
  return Math.abs(z - p.z) < 30 && (d < 6 || (d < 32 && adiff(x, y) < 0.42));
};
var slow = 0.016,
  prK = 1,
  wolno = -60,
  klatka = 0,
  ileFig = 0,
  najazd = 0,
  tv = 15; // bieżące tempo marszu
function frame(now) {
  requestAnimationFrame(frame);
  const raw = (now - last) / 1000,
    dt = Math.min(0.05, raw);
  last = now;
  if (raw < 0.25 && !document.hidden) {
    slow = lerp(slow, raw, 0.05);
    if (slow > 0.0215 && prK > (DUZE ? 0.4 : 0.5)) {
      if (++wolno > 25) {
        prK *= 0.85;
        wolno = -40;
        slow = 0.016;
        R.setPixelRatio(gest());
        R.setSize(W, Hh, false);
      }
    } else wolno = Math.max(0, wolno - 1);
  }
  tm += dt;
  if (!RM || !hero) return;
  const h = hero,
    p = h.o.position;
  let sp = 0;
  if (!busy) {
    let kx = (keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0),
      ky = (keys.w || keys.arrowup ? 1 : 0) - (keys.s || keys.arrowdown ? 1 : 0);
    if (kx || ky) {
      path = [];
      after = null;
      const dx = kx * RT.x - ky * Math.SQRT1_2,
        dy = kx * RT.y + ky * Math.SQRT1_2,
        l = Math.hypot(dx, dy),
        s = ((tv = lerp(h.sp ? tv : 3.5, tempo(p.x, p.y, dx, dy), Math.min(1, dt * 4.5))) * dt) / l;
      for (const [a, b] of [
        [dx, dy],
        [dx, 0],
        [0, dy],
      ]) {
        const z = nav.z(p.x + a * s * 2, p.y + b * s * 2),
          o = nav.osoba(p.x + a * s, p.y + b * s);
        if ((a || b) && z >= 0 && (o > ODSTEP || o > nav.osoba(p.x, p.y)) && Math.abs(z - p.z) < 4.5) {
          p.x += a * s;
          p.y += b * s;
          h.to = Math.atan2(a, -b);
          sp = s * l / dt;
          break;
        }
      }
    }
  }
  if (path.length) {
    // rusza stopniowo i zwalnia przed celem
    let zost = Math.hypot(path[0][0] - p.x, path[0][1] - p.y);
    for (let i = 1; i < path.length && zost < 6; i++) zost += Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]);
    sp = tv = lerp(h.sp ? tv : 3.5, tempo(p.x, p.y, path[0][0] - p.x, path[0][1] - p.y), Math.min(1, dt * 4.5));
    sp = Math.min(sp, 3.2 + 14 * Math.sqrt(Math.min(1, zost / 7)));
    let s = (window.FAST ? 900 : sp) * dt;
    while (s > 0 && path.length) {
      const [x, y] = path[0],
        d = Math.hypot(x - p.x, y - p.y);
      if (d > 0.05) h.to = Math.atan2(x - p.x, -(y - p.y));
      if (d <= s) {
        p.x = x;
        p.y = y;
        s -= d;
        path.shift();
      } else {
        p.x += ((x - p.x) / d) * s;
        p.y += ((y - p.y) / d) * s;
        s = 0;
      }
    }
    if (!path.length && after) {
      const f = after;
      after = null;
      f();
    }
  }
  let sch = null;
  if (!h.fix) {
    const z = nav.z(p.x, p.y);
    sch = schodyTu(p.x, p.y);
    if (sch) p.z = lerp(p.z, lerp(z < 0 ? sch.z : z, sch.z, gladko(0, 0.5, sch.k)), Math.min(1, dt * 12));
    else if (z >= 0) p.z = lerp(p.z, z, Math.min(1, dt * 12));
  }
  h.sp = sp;
  const f0 = Math.sin(h.ph);
  h.tick(dt, tm, sch);
  if (sp && Math.sign(f0) != Math.sign(Math.sin(h.ph))) snd.step(RM.id);
  for (const n of npcs) {
    const o = n.f.o.position;
    n.f.lk = null;
    n.f.slucha = dlgOn && !n.f.say && Math.hypot(p.x - o.x, p.y - o.y) < 20;
    if (!n.f.sp && Math.hypot(p.x - o.x, p.y - o.y) < 20) {
      // najpierw idzie za nim wzrokiem, a całym ciałem odwraca się dopiero przy dużym kącie
      const a = Math.atan2(p.x - o.x, -(p.y - o.y)),
        q = Math.atan2(Math.sin(a - n.f.ang), Math.cos(a - n.f.ang));
      if (Math.abs(q) < 1.9) n.f.lk = q;
      if (n.look !== false && (Math.abs(q) > 0.8 || (dlgOn && Math.abs(q) > 0.3))) n.f.face(p.x, p.y);
    }
    n.f.tick(dt, tm);
  }
  // kamera
  const ar = W / Hh,
    base = ar < 0.8 ? 53 : ar < 1.2 ? 84 : 112;
  najazd = busy && dlgOn ? Math.min(1, najazd + dt / 24) : 0; // w rozmowie kamera powoli się zbliża
  vw = lerp(vw, Math.min(base * zoomK * (busy && dlgOn ? 0.84 - 0.1 * najazd : 1), RM.W), snap ? 1 : Math.min(1, dt * 2.6));
  const hw = vw / 2,
    hh = hw / ar;
  cam.left = -hw;
  cam.right = hw;
  cam.top = hh;
  cam.bottom = -hh;
  cam.updateProjectionMatrix();
  const t = (focus || p).clone();
  if (!focus && sp) {
    // wyprzedza idącego detektywa
    t.x += Math.sin(h.ang) * sp * 0.22;
    t.y -= Math.cos(h.ang) * sp * 0.22;
  }
  t.z += 8;
  const rel = t.sub(RM.c);
  let u = rel.dot(RT) + pan.x,
    v = rel.dot(UP) + pan.y;
  const mu = Math.max(0, RM.W / 2 - hw),
    mv = Math.max(0, RM.H / 2 - hh);
  u = clamp(u, -mu, mu);
  v = clamp(v, -mv, mv);
  const g = RM.c.clone().addScaledVector(RT, u).addScaledVector(UP, v);
  look.lerp(g, snap ? 1 : Math.min(1, dt * (focus ? 2.6 : 3.8)));
  offY = lerp(offY, dlgOn ? -hh * (ar < 0.8 ? 0.34 : 0.26) : 0, snap ? 1 : Math.min(1, dt * 5));
  snap = 0;
  const dr = SPOKOJNIE ? 0 : vw / 112; // kamera jak na ramieniu operatora
  cam.position
    .copy(look)
    .addScaledVector(UP, offY + dr * (0.2 * Math.sin(tm * 0.53 + 1) + 0.09 * Math.sin(tm * 1.27)))
    .addScaledVector(RT, dr * (0.26 * Math.sin(tm * 0.41) + 0.1 * Math.sin(tm * 1.09 + 2)))
    .addScaledVector(V, 600);
  // latarka
  const fl = flash ? 1 : 0;
  spot.intensity = lerp(spot.intensity, fl * 430, Math.min(1, dt * 10));
  RM.lit.visible = spot.intensity > 1;
  spot.visible = RM.lit.visible;
  h.torch = flash;
  h.m.castShadow = false;
  const ca = Math.sin(h.ang),
    cb = -Math.cos(h.ang);
  {
    let tz = 1.5;
    for (const q of hots) if (q.hid && !q.found && !q.f && hasLOS(...q.p)) tz = q.p[2] - p.z;
    tilt = lerp(tilt, tz, Math.min(1, dt * 3));
    h.o.updateMatrixWorld(true);
    if (h.fl) h.fl.children[2].getWorldPosition(spot.position);
    else spot.position.set(p.x + ca * 3, p.y + cb * 3, p.z + 9.5);
    aim.set(
      spot.position.x + ca * (tilt > 4 ? 20 : 13),
      spot.position.y + cb * (tilt > 4 ? 20 : 13),
      p.z + tilt + (h.sp ? 0.35 * Math.sin(h.ph * 2) : 0),
    );
    spot.target.position.copy(aim);
    const L = spot.position.distanceTo(aim);
    beam.visible = spot.intensity > 4 && h.tk > 0.6;
    beam.position.copy(spot.position);
    beam.lookAt(aim);
    beam.scale.set(L * 0.3, L * 0.3, L);
    beam.material.uniforms.k.value = (0.17 * spot.intensity) / 430;
  }
  if (mark.t > 0) {
    mark.t = Math.max(0, mark.t - dt * (path.length ? 0.5 : 2));
    const k = 1.1 + 0.5 * Math.sin(tm * 5);
    mark.scale.setScalar(k);
    mark.material.opacity = Math.min(0.9, mark.t * 2);
  } else mark.material.opacity = 0;
  h.lk = null;
  if (near && !sp && !busy) {
    const a = Math.atan2(near.p[0] - p.x, -(near.p[1] - p.y)) - h.ang,
      q = Math.atan2(Math.sin(a), Math.cos(a));
    if (Math.abs(q) < 1.7) h.lk = q;
  }
  const naKogo = dlgOn && focus ? focus : sp && path.length > 1 ? { x: path[Math.min(3, path.length - 1)][0], y: path[Math.min(3, path.length - 1)][1] } : null;
  if (naKogo) {
    // w rozmowie patrzy na rozmówcę, w marszu najpierw głowa skręca tam, dokąd idzie
    const a = Math.atan2(naKogo.x - p.x, -(naKogo.y - p.y)) - h.ang,
      q = Math.atan2(Math.sin(a), Math.cos(a));
    if (Math.abs(q) < 1.9) h.lk = q * (dlgOn ? 1 : 0.7);
  }
  if (dn && !busy && !dn[3] && pts.size == 1 && performance.now() - dn[2] > 260) {
    const q = [...pts.values()][0];
    if (!(dn[4] > tm)) {
      dn[4] = tm + 0.16;
      dn[5] = 1;
      walkClick(q[0], q[1]);
    }
  }
  // drgania świateł
  if (Math.random() < dt * 0.12) flick = 0.35;
  flick = Math.max(0, flick - dt);
  const k = (dark ? 0.16 : 1) * (1 - 0.02 * Math.sin(tm * 13) * Math.sin(tm * 3.1) - (flick > 0 && Math.random() < 0.5 ? 0.12 : 0));
  bgK = lerp(bgK, k, Math.min(1, dt * (dark ? 20 : 12)));
  bgM.color.setScalar(bgK);
  LU.amb.value.set(0.05, 0.08, 0.1).multiplyScalar(bgK);
  for (const [s, a] of glows) s.material.opacity = bgK * (0.045 + 0.02 * Math.sin(tm * 0.7 + a) + 0.012 * Math.sin(tm * 2.3 + a * 3));
  if (rain) {
    const a = rain.geometry.attributes.position.array;
    rain.d.forEach((d, i) => {
      d[2] -= d[3] * dt;
      if (d[2] < 0) {
        d[2] = 60;
        d[0] = Math.random() * 130 - 65;
        d[1] = Math.random() * 80 - 42;
      }
      const j = i * 6;
      a[j] = d[0];
      a[j + 1] = d[1];
      a[j + 2] = d[2];
      a[j + 3] = d[0] - 0.25;
      a[j + 4] = d[1] + 0.1;
      a[j + 5] = d[2] + 3.2;
    });
    rain.geometry.attributes.position.needsUpdate = true;
  }
  if (dlgOn) PORTRET.tik(dt);
  klatka++;
  const okno = !snap && document.querySelector('.scr.on:not(#zoom)');
  if (!okno || klatka % 12 == 0) {
    if (sp || flash || ileFig != FIGS.length || npcs.some((n) => n.f.sp || n.f.say) || klatka % 3 == 0) {
      shadows(dt);
      ileFig = FIGS.length;
    }
    R.render(S, cam);
  }
  let bd = 1e9;
  near = null;
  for (const q of hots) {
    if (q.f) {
      const o = q.f.o.position;
      q.p = [o.x, o.y, o.z + q.h];
    }
    if (q.hid && !q.found) {
      if (flash && hasLOS(...q.p)) {
        q.t = (q.t || 0) + dt;
        if (q.t > 0.35) {
          q.found = 1;
          snd.found();
          toast('Latarka coś odkryła');
          GL.hint('Latarka coś odkryła', !busy);
        }
      } else q.t = 0;
    }
    const vis = !q.hid || !!q.found;
    if (q.wi !== vis) {
      q.wi = vis;
      q.el.style.display = vis ? '' : 'none';
    }
    if (!vis) continue;
    const [x, y] = scr(...q.p);
    if (q.lw == null) q.lw = q.el.querySelector('span')?.offsetWidth || 0;
    {
      const f = x + q.lw + 24 > W && x > W / 2;
      if (q.fl !== f) {
        q.fl = f;
        q.el.classList.toggle('flip', f);
      }
      const m = ((f ? x : W - x) - 24) | 0;
      if (m !== q.m) {
        q.m = m;
        q.el.style.setProperty('--m', Math.max(90, m) + 'px');
      }
    }
    {
      const t = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
      if (t !== q.tr) q.el.style.transform = q.tr = t;
    }
    const d = Math.hypot(q.p[0] - p.x, q.p[1] - p.y);
    if (d < bd && d < 13 && Math.abs(q.p[2] - p.z) < 22) {
      bd = d;
      near = q;
    }
  }
  for (const q of hots)
    if (q.nr !== (q == near)) {
      q.nr = q == near;
      q.el.classList.toggle('near', q.nr);
    }
}
const SPOKOJNIE = matchMedia('(prefers-reduced-motion: reduce)').matches;
let focus = null,
  dlgOn = 0,
  dark = 0,
  bgK = 1,
  tilt = 1.5;
