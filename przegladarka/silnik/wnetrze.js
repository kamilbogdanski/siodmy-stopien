// ── lokacja ──
const imgs = {};
const im = async (k, u) =>
  imgs[k] ||
  (imgs[k] = await new Promise((r, j) => {
    const i = new Image();
    i.onload = () => r(i);
    i.onerror = j;
    i.src = u;
  }));
// Komputer z myszą dociąga ostrzejsze tła z folderu tla/ (te same obrazy co w Godocie). Telefon ich nie pobiera.
const DUZE = !!A.duze && /^http/.test(location.protocol) && matchMedia('(hover: hover) and (pointer: fine)').matches;
// podmienia teksturę na ostrzejszą, gdy się wczyta; bez pliku zostaje zwykła
async function ostrzej(mat, plik) {
  const i = new Image();
  i.crossOrigin = 'anonymous';
  i.src = `tla/${plik}.webp`;
  try {
    await i.decode();
  } catch {
    return;
  }
  const s = mat.map;
  if (mat.stare || !s) return; // gracz zdążył wyjść do innego miejsca
  const t = s.clone();
  t.source = new T.Source(i);
  t.needsUpdate = true;
  mat.map = t;
  s.dispose();
}
let RM = null,
  grp = null,
  hero = null,
  npcs = [],
  hots = [],
  zoomK = 1,
  pan = new T.Vector2(),
  look = new T.Vector3(),
  offY = 0,
  flash = false,
  aim = new T.Vector3(),
  path = [],
  after = null,
  busy = 0,
  rain = null,
  glows = [],
  flick = 0,
  bgM = null;
const lin = (h) => new T.Color(h);
async function loadRoom(id) {
  const m = A.rooms[id];
  if (grp) {
    S.remove(grp);
    grp.traverse((o) => {
      o.geometry?.dispose();
      if (o.material) {
        o.material.stare = 1;
        o.material.map?.dispose();
        o.material.dispose();
      }
    });
  }
  npcs.forEach((n) => n.f.kill());
  npcs = [];
  glows = [];
  rain = null;
  grp = new T.Group();
  S.add(grp);
  const c = new T.Vector3(...m.c),
    W = m.w,
    H = (W * m.res[1]) / m.res[0],
    tx = async (k) => {
      const t = new T.Texture(await im(id + k, m[k]));
      t.colorSpace = T.SRGBColorSpace;
      t.generateMipmaps = true;
      t.anisotropy = 4;
      t.needsUpdate = true;
      return t;
    };
  bgM = new T.MeshBasicMaterial({ map: await tx('bg'), depthTest: false, depthWrite: false });
  const bg = new T.Mesh(new T.PlaneGeometry(W, H), bgM);
  bg.quaternion.copy(Q);
  bg.position.copy(c);
  bg.renderOrder = -10;
  grp.add(bg);
  const b = b64(m.b),
    u = new Uint16Array(b, 0, m.nv * 3),
    ix = m.nv > 65535 ? new Uint32Array(b.slice(m.nv * 6), 0, m.nf) : new Uint16Array(b, m.nv * 6, m.nf),
    p = new Float32Array(m.nv * 3),
    uv = new Float32Array(m.nv * 2),
    v = new T.Vector3();
  for (let i = 0; i < m.nv; i++) {
    for (let k = 0; k < 3; k++) p[i * 3 + k] = m.lo[k] + (u[i * 3 + k] / 65535) * (m.hi[k] - m.lo[k]);
    v.set(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]).sub(c);
    uv[i * 2] = v.dot(RT) / W + 0.5;
    uv[i * 2 + 1] = v.dot(UP) / H + 0.5;
  }
  const g = new T.BufferGeometry();
  g.setAttribute('position', new T.BufferAttribute(p, 3));
  g.setAttribute('uv', new T.BufferAttribute(uv, 2));
  g.setIndex(new T.BufferAttribute(ix, 1));
  g.computeVertexNormals();
  const d = new T.Mesh(
    g,
    new T.MeshBasicMaterial({ colorWrite: false, side: T.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 2 }),
  );
  d.renderOrder = -6;
  d.castShadow = true;
  grp.add(d);
  const fs = new T.Mesh(g, floorSh);
  fs.renderOrder = -5;
  grp.add(fs);
  const l = new T.Mesh(
    g,
    new T.MeshLambertMaterial({
      map: await tx('alb'),
      flatShading: true,
      blending: T.AdditiveBlending,
      transparent: true,
      depthWrite: false,
      side: T.DoubleSide,
      polygonOffset: true,
      polygonOffsetFactor: 0.5,
      polygonOffsetUnits: 1,
    }),
  );
  l.renderOrder = -4;
  l.receiveShadow = true;
  grp.add(l);
  l.visible = false;
  if (DUZE) {
    ostrzej(bgM, id);
    ostrzej(l.material, `${id}-kolor`);
  }
  RM = { id, m, W, H, c, pick: d, lit: l, nav: m.nav };
  m.lights
    .map(([x, y, z, h, e]) => {
      const k = lin(h);
      return [x, y, z, k, Math.min(e, 9000)];
    })
    .sort((a, b) => b[4] - a[4])
    .slice(0, 14)
    .forEach(([x, y, z, k, e], i) => {
      LU.rl.value[i].set(x, y, z, 1);
      LU.rc.value[i].set(k.r, k.g, k.b).multiplyScalar(e * 0.085);
    });
  for (let i = m.lights.length; i < 14; i++) LU.rc.value[i].set(0, 0, 0);
  m.lights
    .filter((q) => q[4] > 1200)
    .slice(0, 9)
    .forEach(([x, y, z, h, e], i) => {
      const s = new T.Sprite(
        new T.SpriteMaterial({ map: soft, color: h, blending: T.AdditiveBlending, transparent: true, depthTest: false, opacity: 0 }),
      );
      s.position.set(x, y, Math.max(4, z * 0.7));
      const k = 26 + Math.min(30, e / 250);
      s.scale.set(k * 1.6, k, 1);
      s.renderOrder = 4;
      grp.add(s);
      glows.push([s, i * 1.7, x, y]);
    });
  if (m.rain) {
    const n = 700,
      P = new Float32Array(n * 6);
    const r = new T.BufferGeometry();
    r.setAttribute('position', new T.BufferAttribute(P, 3));
    rain = new T.LineSegments(r, new T.LineBasicMaterial({ color: 0x9fd8e8, transparent: true, opacity: 0.2, depthWrite: false }));
    rain.frustumCulled = false;
    rain.renderOrder = 5;
    rain.d = Array.from({ length: n }, () => [
      Math.random() * 130 - 65,
      Math.random() * 80 - 42,
      Math.random() * 60,
      90 + Math.random() * 50,
    ]);
    grp.add(rain);
  }
}
const soft = (() => {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const x = c.getContext('2d'),
    g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  for (let i = 0; i <= 10; i++)
    g.addColorStop(i / 10, `rgba(255,255,255,${(Math.exp(-(((i / 10) * 2.2) ** 2)) - ((0.008 * i) / 10) * 1).toFixed(3)})`);
  g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  return new T.CanvasTexture(c);
})();
