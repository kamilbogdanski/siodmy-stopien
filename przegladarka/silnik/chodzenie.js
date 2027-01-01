// ── nawigacja ──
const ODSTEP = 5.5; // tak blisko (55 cm) detektyw podchodzi do innych, dalej ich omija
const nav = {
  i: (x, y) => {
    const n = RM.nav,
      a = Math.round(x - n.x),
      b = Math.round(y - n.y);
    return a < 0 || b < 0 || a >= n.w || b >= n.h ? -1 : b * n.w + a;
  },
  z(x, y) {
    const i = this.i(x, y);
    return i < 0 ? -1 : RM.nav.z[i];
  },
  // wysokość pola, na które można wejść; -1 to przeszkoda albo stojąca tam osoba
  p: (i) => (i < 0 || RM.nav.b?.[i] ? -1 : RM.nav.z[i]),
  // odległość do najbliższej osoby i zajęte przez nie pola
  osoba: (x, y) => npcs.reduce((d, n) => Math.min(d, Math.hypot(x - n.f.o.position.x, y - n.f.o.position.y)), 1e9),
  osoby() {
    const n = RM.nav;
    n.b = n.z.map((z, i) => (z >= 0 && this.osoba((i % n.w) + n.x, ((i / n.w) | 0) + n.y) < ODSTEP ? 1 : 0));
    RM.rs = null;
  },
  near(x, y, z) {
    const n = RM.nav;
    let bi = -1,
      bd = 1e9;
    for (let i = 0; i < n.z.length; i++)
      if (this.p(i) >= 0) {
        const a = (i % n.w) + n.x - x,
          b = ((i / n.w) | 0) + n.y - y,
          c = z == null ? 0 : (n.z[i] - z) * 1.5,
          d = a * a + b * b + c * c;
        if (d < bd) {
          bd = d;
          bi = i;
        }
      }
    return bi;
  },
  path(x, y, g) {
    const n = RM.nav;
    let s = this.i(x, y);
    if (this.p(s) < 0) s = this.near(x, y);
    const N = n.z.length,
      G = new Float32Array(N).fill(1e9),
      F = new Int32Array(N).fill(-1),
      gx = g % n.w,
      gy = (g / n.w) | 0,
      h = (i) => Math.hypot((i % n.w) - gx, ((i / n.w) | 0) - gy),
      hp = [[h(s), s]];
    G[s] = 0;
    const push = (e) => {
        let i = hp.length;
        hp.push(e);
        while (i) {
          const p = (i - 1) >> 1;
          if (hp[p][0] <= e[0]) break;
          hp[i] = hp[p];
          i = p;
        }
        hp[i] = e;
      },
      pop = () => {
        const t = hp[0],
          e = hp.pop();
        if (hp.length) {
          let i = 0;
          for (;;) {
            let c = 2 * i + 1;
            if (c >= hp.length) break;
            if (c + 1 < hp.length && hp[c + 1][0] < hp[c][0]) c++;
            if (hp[c][0] >= e[0]) break;
            hp[i] = hp[c];
            i = c;
          }
          hp[i] = e;
        }
        return t;
      };
    while (hp.length) {
      const [, c] = pop();
      if (c == g) break;
      const cx = c % n.w,
        cy = (c / n.w) | 0;
      for (let dy = -1; dy < 2; dy++)
        for (let dx = -1; dx < 2; dx++) {
          if (!dx && !dy) continue;
          const X = cx + dx,
            Y = cy + dy;
          if (X < 0 || Y < 0 || X >= n.w || Y >= n.h) continue;
          const k = Y * n.w + X;
          if (this.p(k) < 0 || Math.abs(n.z[k] - n.z[c]) > 4) continue;
          if (dx && dy && (this.p(cy * n.w + X) < 0 || this.p(Y * n.w + cx) < 0)) continue;
          const q = G[c] + Math.hypot(dx, dy);
          if (q < G[k]) {
            G[k] = q;
            F[k] = c;
            push([q + h(k), k]);
          }
        }
    }
    if (F[g] < 0 && g != s) return [];
    const P = [];
    for (let c = g; c >= 0 && P.length < N; c = F[c]) P.push([(c % n.w) + n.x, ((c / n.w) | 0) + n.y]);
    P.reverse();
    const o = [P[0]];
    let a = 0;
    while (a < P.length - 1) {
      let b = Math.min(P.length - 1, a + 40);
      while (b > a + 1 && !this.los(P[a], P[b])) b--;
      o.push(P[b]);
      a = b;
    }
    return o.slice(1);
  },
  los(a, b) {
    const d = Math.hypot(b[0] - a[0], b[1] - a[1]),
      k = Math.ceil(d * 2);
    const w = (x, y) => this.p(this.i(x, y));
    let pz = w(...a);
    for (let i = 1; i <= k; i++) {
      const z = w(lerp(a[0], b[0], i / k), lerp(a[1], b[1], i / k));
      if (z < 0 || Math.abs(z - pz) > 4) return false;
      pz = z;
    }
    return true;
  },
};
function walkTo(x, y, cb, z, g) {
  const p = hero.o.position;
  g ??= nav.near(x, y, z);
  path = nav.path(p.x, p.y, g);
  after = cb || null;
  if (!path.length && cb) {
    after = null;
    cb();
  }
}
// miejsca, do których da się dojść z obecnej pozycji
function reach() {
  const n = RM.nav,
    p = hero.o.position;
  let s = nav.i(p.x, p.y);
  if (nav.p(s) < 0) s = nav.near(p.x, p.y, p.z);
  if (RM.rs?.has(s)) return RM.rs;
  const S = new Set([s]),
    q = [s];
  while (q.length) {
    const c = q.pop(),
      x = c % n.w,
      y = (c / n.w) | 0;
    for (const [a, b] of [
      [1, 0],
      [-1, 0],
      [0, 1],
      [0, -1],
    ]) {
      const X = x + a,
        Y = y + b;
      if (X < 0 || Y < 0 || X >= n.w || Y >= n.h) continue;
      const k = Y * n.w + X;
      if (nav.p(k) >= 0 && !S.has(k) && Math.abs(n.z[k] - n.z[c]) <= 4) {
        S.add(k);
        q.push(k);
      }
    }
  }
  return (RM.rs = S);
}
function walkClick(cx, cy, quiet) {
  const n = RM.nav,
    h = hit(cx, cy),
    px = W / (cam.right * 2);
  let g = -1,
    bd = 1e9;
  for (const i of reach()) {
    const x = (i % n.w) + n.x,
      y = ((i / n.w) | 0) + n.y,
      z = n.z[i];
    let d;
    if (h) d = Math.hypot(x - h.x, y - h.y) + Math.abs(z - h.z) * (Math.abs(z - h.z) < 3 ? 0.1 : 0.45);
    else {
      const q = scr(x, y, z);
      d = Math.hypot(q[0] - cx, q[1] - cy) / px;
    }
    if (d < bd) {
      bd = d;
      g = i;
    }
  }
  if (g < 0) return;
  const x = (g % n.w) + n.x,
    y = ((g / n.w) | 0) + n.y;
  pan.set(0, 0);
  const f = h ? [h.x, h.y] : [x, y],
    turn = () => {
      if (Math.hypot(f[0] - hero.o.position.x, f[1] - hero.o.position.y) > 1.6) hero.face(...f);
    };
  walkTo(x, y, turn, 0, g);
  if (!quiet) {
    mark.position.set(x, y, n.z[g] + 0.3);
    mark.t = 1;
  }
}
const mark = new T.Mesh(
  new T.RingGeometry(0.82, 1, 40),
  new T.MeshBasicMaterial({ color: 0xffb768, transparent: true, depthWrite: false, opacity: 0 }),
);
mark.renderOrder = 2;
mark.t = 0;
S.add(mark);
// snop światła przypięty do latarki w dłoni
const beam = new T.Mesh(
  new T.ConeGeometry(1, 1, 40, 1, true).translate(0, -0.5, 0).rotateX(-Math.PI / 2),
  new T.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    side: T.DoubleSide,
    blending: T.AdditiveBlending,
    uniforms: { k: { value: 0 } },
    vertexShader:
      'varying float d;varying vec3 n,v;void main(){d=position.z;vec4 q=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=vec3(0.,0.,1.);gl_Position=projectionMatrix*q;}',
    fragmentShader:
      'uniform float k;varying float d;varying vec3 n,v;void main(){float a=pow(1.-clamp(d,0.,1.),1.1)*pow(abs(dot(normalize(n),v)),1.6);gl_FragColor=vec4(vec3(.86,.93,1.)*a*k,1.);}',
  }),
);
beam.renderOrder = 4;
beam.visible = false;
S.add(beam);
