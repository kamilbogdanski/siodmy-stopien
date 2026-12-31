// ── stopy na schodach ──
// Każda stopa ląduje na konkretnym stopniu i stoi na nim, aż ciało przejdzie dalej. Bieg schodów opisuje uklad.js:
// os: kierunek wchodzenia ('x' albo 'y'), od: krawędź pierwszego stopnia, krok: głębokość, n: ile stopni,
// dol: wysokość podłogi, wys: wysokość stopnia, bok: zakres szerokości [od, do]
const PLASKO = [2.6, 4.2, 6]; // odległości między stopami na podłodze tuż przed schodami i za nimi
const biegi = {};
function biegiPokoju(id) {
  if (biegi[id]) return biegi[id];
  const L = (id == 'schody' && UKLAD_SCHODY.biegi) || [];
  return (biegi[id] = L.map((b) => {
    const P = [],
      I = [];
    for (let i = -4; i < b.n + 3; i++) {
      const j = clamp(i, -1, b.n - 1);
      let p = b.od + b.krok * (j + 1) - 0.1;
      for (let q = 0; q < -1 - i; q++) p -= PLASKO[q];
      for (let q = 0; q < i - b.n + 1; q++) p += PLASKO[q];
      I.push(i);
      P.push(p);
    }
    return { ...b, I, P, B: P.map((p) => p - 1.5) };
  }));
}
const gladko = (a, b, x) => {
    x = clamp((x - a) / (b - a), 0, 1);
    return x * x * (3 - 2 * x);
  },
  wysStopnia = (b, i) => b.dol + b.wys * clamp(i + 1, 0, b.n),
  gdzieBieg = (b, x, y) => (b.os == 'y' ? [y, x] : [x, y]),
  // numer kroku (ułamkowy) i miejsce kolejnych stóp dla położenia ciała
  krokBiegu = (b, s) => {
    const B = b.B,
      n = B.length - 1;
    let j = 0;
    while (j < n - 1 && s > B[j + 1]) j++;
    return b.I[j] + (s - B[j]) / (B[j + 1] - B[j]);
  },
  miejsceStopy = (b, i) => b.P[clamp(i - b.I[0], 0, b.P.length - 1)];
// opis miejsca na schodach: który bieg, krok, wysokość ciała, siła prowadzenia stóp
function schodyTu(x, y) {
  let o = null;
  for (const b of biegiPokoju(RM.id)) {
    const [s, q] = gdzieBieg(b, x, y);
    if (q < b.bok[0] || q > b.bok[1] || s < b.B[0] || s > b.B[b.B.length - 1]) continue;
    const u = krokBiegu(b, s),
      k = gladko(-3.6, -2.4, u) * (1 - gladko(b.n + 0.6, b.n + 1.8, u));
    if (k > (o?.k || 0)) {
      const i = Math.floor(u);
      o = { b, u, k, s, z: lerp(wysStopnia(b, i), wysStopnia(b, i + 1), u - i) };
    }
  }
  return o;
}
// wysokość podłogi albo stopnia dokładnie pod punktem
function podStopa(x, y, zast) {
  for (const b of biegiPokoju(RM.id)) {
    const [s, q] = gdzieBieg(b, x, y);
    if (q < b.bok[0] - 1 || q > b.bok[1] + 1 || s < b.od - 2 || s > b.od + b.krok * b.n + 2) continue;
    return wysStopnia(b, Math.floor((s - b.od) / b.krok));
  }
  const z = nav.z(x, y);
  return z < 0 ? zast : z;
}
// tempo marszu: na płaskim jak dotąd, na stopniach jeden stopień na krok
function tempo(x, y, dx, dy) {
  const h = schodyTu(x, y);
  if (!h) return 15;
  const { b, u, k } = h,
    j = clamp(Math.floor(u) - b.I[0], 0, b.B.length - 2),
    c = Math.abs(b.os == 'y' ? dy : dx) / (Math.hypot(dx, dy) || 1),
    v = lerp(1.9, 3.3, k) * (b.B[j + 1] - b.B[j]);
  return lerp(15, Math.min(15, v), k * gladko(0.3, 0.8, c));
}
const NOGI = [
    [BI('L Thigh'), BI('L Calf'), BI('L Foot'), BI('L Toe0')],
    [BI('R Thigh'), BI('R Calf'), BI('R Foot'), BI('R Toe0')],
  ],
  FAZA_L = -0.2, // faza chodu, w której lewa stopa stoi pod ciałem
  v1 = new T.Vector3(),
  v2 = new T.Vector3(),
  v3 = new T.Vector3(),
  XA = new T.Vector3(1, 0, 0);
// wymiary buta w pozie spoczynkowej: kostka nad podeszwą, obrys podeszwy względem kostki
function but(f, k) {
  const B = f.bn,
    ch = [];
  for (let i = NOGI[k][3]; i >= 0; i = f.par[i]) ch.unshift(i);
  const M = {},
    loc = A.ch[f.id].loc;
  let m = new T.Matrix4();
  for (const i of ch) {
    const l = loc[i];
    m = m.clone().multiply(new T.Matrix4().compose(v1.set(l[0], l[1], l[2]), q1.set(l[3], l[4], l[5], l[6]), new T.Vector3(1, 1, 1)));
    M[i] = m;
  }
  const a = new T.Vector3().setFromMatrixPosition(M[NOGI[k][2]]),
    g = f.m.geometry,
    P = g.attributes.position,
    I = g.attributes.skinIndex,
    W = g.attributes.skinWeight;
  let dn = 1e9;
  const E = Array.from({ length: 16 }, () => [-1e9, 0, 0]);
  for (let i = 0; i < P.count; i++) {
    let w = 0;
    for (let j = 0; j < 4; j++) if (I.array[i * 4 + j] == NOGI[k][2] || I.array[i * 4 + j] == NOGI[k][3]) w += W.array[i * 4 + j];
    if (w < 200 || P.getZ(i) > a.z) continue;
    dn = Math.min(dn, P.getZ(i));
    // obrys podeszwy: najdalsze punkty w 16 kierunkach
    E.forEach((e, j) => {
      const x = P.getX(i) - a.x,
        y = P.getY(i) - a.y,
        d = x * Math.cos((j * Math.PI) / 8) + y * Math.sin((j * Math.PI) / 8);
      if (d > e[0]) e.splice(0, 3, d, x, y);
    });
  }
  return { q: new T.Quaternion().setFromRotationMatrix(M[NOGI[k][2]]), h: a.z - dn, bok: a.x, E };
}
// ustawia nogi figury na stopniach; h: wynik schodyTu, w: ile w tym ruchu (0 stoi, 1 idzie)
Fig.prototype.stopy = function (dt, h) {
  const t = (this.sto ??= { b: [but(this, 0), but(this, 1)], F: [], q: [0, 0], k: 0, kr: 0, dr: 0, par: 0 }),
    p = this.o.position,
    B = this.bn,
    ca = Math.cos(this.ang),
    sa = Math.sin(this.ang),
    naS = (x, y) => [p.x + x * ca - y * sa, p.y + x * sa + y * ca];
  t.k = h ? h.k : 0;
  if (!h) {
    t.F = [];
    t.dr = 0;
    return;
  }
  const { b, u } = h,
    os = b.os == 'y' ? [0, 1] : [1, 0],
    // kierunek patrzenia względem wchodzenia: 1 w górę, -1 w dół
    c = sa * os[0] - ca * os[1],
    pl = gladko(0.25, 0.6, Math.abs(c)) * h.k * this.w,
    z0 = p.z;
  // miednica niżej, żeby obie nogi sięgały stopni
  this.o.updateMatrixWorld(true);
  const C = [];
  for (let k = 0; k < 2; k++) {
    const ft = NOGI[k][2],
      bt = t.b[k],
      A0 = v1.setFromMatrixPosition(B[ft].matrixWorld).clone(),
      // zasięg buta wzdłuż schodów od kostki w stronę szczytu
      za = Math.max(...bt.E.map(([, x, y]) => (x * ca - y * sa) * os[0] + (x * sa + y * ca) * os[1]));
    // stopa z nagranego ruchu, podniesiona do tego, co jest pod butem
    const spod = (x, y) => {
      let g = -1;
      for (const [, a, e] of bt.E)
        g = Math.max(g, podStopa(x + a * ca - e * sa, y + a * sa + e * ca, z0));
      return g;
    };
    // krok z planu
    let i = 2 * Math.floor((u - t.par - k + 1) / 2) + t.par + k,
      f = u - i, // od -1 do 1, stopa stoi do ±0.6
      sP,
      zP,
      un = 0,
      lot = 0;
    if (Math.abs(f) <= 0.6) {
      sP = miejsceStopy(b, i);
      zP = wysStopnia(b, i);
    } else {
      const a = f > 0 ? i : i - 2,
        g = f > 0 ? (f - 0.6) / 0.8 : (f + 1.4) / 0.8,
        eh = gladko(0.26, 1, g),
        ev = gladko(0, 0.6, g);
      sP = lerp(miejsceStopy(b, a), miejsceStopy(b, a + 2), eh);
      zP = lerp(wysStopnia(b, a), wysStopnia(b, a + 2), ev) + 0.75 * Math.sin(Math.PI * g);
      un = Math.sin(Math.PI * g);
      lot = 1;
    }
    const bok0 = (k ? -1 : 1) * Math.abs(bt.bok) * 1.05,
      [bx, by] = naS(bok0, 0),
      qc = b.os == 'y' ? bx : by;
    // w powietrzu stopa wraca na szerokość bioder, na stopniu nie ślizga się w bok
    if (!t.F[k] || t.kr < 0.05) t.q[k] = qc;
    else if (lot) t.q[k] = lerp(t.q[k], qc, Math.min(1, dt * 14));
    else t.q[k] = clamp(t.q[k], qc - 1.6, qc + 1.6);
    const sA = sP - za,
      X = b.os == 'y' ? t.q[k] : sA,
      Y = b.os == 'y' ? sA : t.q[k];
    // stanie: but dosunięty do krawędzi najbliższego stopnia
    let [ax, ay] = this.w > 0.98 ? [A0.x, A0.y] : naS(bok0, 0);
    if (this.w <= 0.98) {
      ax = lerp(ax, A0.x, this.w);
      ay = lerp(ay, A0.y, this.w);
    }
    let sa_ = b.os == 'y' ? ay : ax;
    if (sa_ + za > b.od - 0.8 && sa_ + za < b.od + b.krok * b.n && !(pl > 0.98)) {
      const kr = b.od + Math.round((sa_ + za - b.od) / b.krok) * b.krok - 0.1;
      sa_ = lerp(kr - za, sa_, this.w);
      if (b.os == 'y') ay = sa_;
      else ax = sa_;
    }
    const zs = spod(ax, ay) + bt.h + this.w * Math.max(0, A0.z - z0 - bt.h);
    const G = new T.Vector3(lerp(ax, X, pl), lerp(ay, Y, pl), lerp(zs, zP + bt.h, pl) + 4 * pl * (1 - pl) * 0.5 * (h.k > 0.9 ? 1 : 0));
    if (pl > 0.02 && pl < 0.98) G.z = Math.max(G.z, spod(G.x, G.y) + bt.h);
    // bez przeskoków przy zmianie kierunku i zatrzymaniu
    const F = (t.F[k] ??= A0.clone());
    v2.copy(G).sub(F);
    const l = v2.length(),
      mx = 46 * dt;
    if (l > mx && !window.FAST) v2.multiplyScalar(mx / l);
    const x0 = F.x,
      y0 = F.y,
      z1 = F.z;
    F.add(v2);
    const dno = l <= mx ? -1e9 : spod(F.x, F.y) + bt.h;
    if (dno > z1 + mx && !window.FAST) {
      // najpierw w górę, dopiero potem nad wyższy stopień
      F.x = x0;
      F.y = y0;
      F.z = z1 + mx;
    } else F.z = Math.max(F.z, dno);
    C.push({ F, un, lot, f, za });
  }
  t.kr = pl;
  // ile obniżyć biodra
  const kk = gladko(0, 0.6, h.k),
    L = 3.9904 + 3.9669;
  let dr = 0;
  C.forEach((q, k) => {
    v1.setFromMatrixPosition(B[NOGI[k][0]].matrixWorld);
    const r = L * 0.985,
      d2 = (v1.x - q.F.x) ** 2 + (v1.y - q.F.y) ** 2,
      zm = q.F.z + Math.sqrt(Math.max(1, r * r - d2));
    dr = Math.max(dr, v1.z - zm);
  });
  t.dr = lerp(t.dr, dr * kk, Math.min(1, dt * 14));
  B[0].position.z -= t.dr;
  this.o.updateMatrixWorld(true);
  const qo = q3.setFromAxisAngle(ZA, this.ang).clone();
  C.forEach((q, k) => {
    const [th, cf, ft, to] = NOGI[k],
      bt = t.b[k],
      H = v1.setFromMatrixPosition(B[th].matrixWorld).clone(),
      K0 = v2.setFromMatrixPosition(B[cf].matrixWorld).clone(),
      A0 = v3.setFromMatrixPosition(B[ft].matrixWorld).clone(),
      a = 3.9904,
      e = 3.9669,
      G = A0.clone().lerp(q.F, kk),
      D = G.clone().sub(H),
      d = clamp(D.length(), 1.5, (a + e) * 0.998);
    D.normalize();
    // kolano zgina się do przodu
    const pole = new T.Vector3(sa, -ca, 0).lerp(K0.clone().sub(H).lerp(K0.clone().sub(A0), 0.5).normalize(), 0.25 * (1 - kk));
    pole.addScaledVector(D, -pole.dot(D)).normalize();
    const cs = clamp((a * a + d * d - e * e) / (2 * a * d), -1, 1),
      K = H.clone()
        .addScaledVector(D, a * cs)
        .addScaledVector(pole, a * Math.sqrt(1 - cs * cs));
    const obroc = (bi, z, ku) => {
      // obrót kości w przestrzeni świata, przeliczony na układ rodzica
      const R_ = new T.Quaternion().setFromUnitVectors(z.normalize(), ku.normalize()),
        pw = B[f0(bi)].getWorldQuaternion(new T.Quaternion()),
        w = B[bi].getWorldQuaternion(new T.Quaternion()).premultiply(R_);
      B[bi].quaternion.copy(pw.invert().multiply(w));
      B[bi].updateMatrixWorld(true);
    };
    const f0 = (bi) => this.par[bi];
    obroc(th, K0.sub(H), K.clone().sub(H));
    const K1 = v2.setFromMatrixPosition(B[cf].matrixWorld).clone(),
      A1 = v3.setFromMatrixPosition(B[ft].matrixWorld).clone(),
      A2 = H.clone().addScaledVector(D, d);
    obroc(cf, A1.sub(K1), A2.sub(K1));
    // podeszwa równolegle do stopnia, w powietrzu czubek lekko w dół
    const fl = kk * Math.max(1 - this.w, gladko(0, 0.7, h.k)),
      qa = B[ft].getWorldQuaternion(new T.Quaternion()),
      qp = qo.clone().multiply(new T.Quaternion().setFromAxisAngle(XA, 0.12 * q.un * (c > 0 ? -1 : 1))).multiply(bt.q);
    qa.slerp(qp, fl);
    B[ft].quaternion.copy(B[cf].getWorldQuaternion(new T.Quaternion()).invert().multiply(qa));
    const tl = A.ch[this.id].loc[to];
    B[to].quaternion.slerp(q2.set(tl[3], tl[4], tl[5], tl[6]), fl);
    B[ft].updateMatrixWorld(true);
  });
};
// faza ruchu rąk i tułowia zgodna ze stopami
Fig.prototype.fazaSchodow = function (h, dt) {
  const t = this.sto;
  if (!t || !h || !this.sp) return 0;
  const c = h.b.os == 'y' ? -Math.cos(this.ang) : Math.sin(this.ang);
  if (Math.abs(c) < 0.35) return 0;
  const zn = Math.sign(c),
    cel = (par) => FAZA_L + zn * Math.PI * (h.u - par),
    rz = (a) => Math.atan2(Math.sin(a), Math.cos(a));
  // przy wejściu na schody wybiera nogę, której kolej wypada bliżej
  if (t.kr < 0.05) t.par = Math.abs(rz(cel(0) - this.ph)) < Math.PI / 2 ? 0 : 1;
  this.ph += rz(cel(t.par) - this.ph) * Math.min(1, dt * 10) * h.k;
  return h.k;
};
