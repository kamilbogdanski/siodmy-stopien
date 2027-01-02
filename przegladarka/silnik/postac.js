// ── postacie ── (Microsoft Rocketbox, licencja MIT; ruch nagrany z aktorów)
const LU = {
  rl: { value: Array.from({ length: 14 }, () => new T.Vector4(0, 0, -999, 1)) },
  rc: { value: Array.from({ length: 14 }, () => new T.Vector3()) },
  amb: { value: new T.Vector3(0.05, 0.08, 0.1) },
};
// mapy cieni postaci: kadr 2x2, każda figura ma własną kamerę ustawioną wzdłuż głównego światła
const SH = {
  rt: new T.WebGLRenderTarget(1024, 1024, { type: T.HalfFloatType, minFilter: T.NearestFilter, magFilter: T.NearestFilter }),
  u: {
    sT: { value: null },
    sM: { value: Array.from({ length: 4 }, () => new T.Matrix4()) },
    sK: { value: [0, 0, 0, 0] },
    sD: { value: Array.from({ length: 4 }, () => new T.Vector3(0, 0, 1)) },
  },
  cam: new T.OrthographicCamera(-13, 13, 13, -13, 1, 90),
  mt: new T.ShaderMaterial({
    side: T.DoubleSide,
    vertexShader:
      '#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <begin_vertex>\n#include <skinbase_vertex>\n#include <skinning_vertex>\n#include <project_vertex>\n}',
    fragmentShader: 'void main(){gl_FragColor=vec4(gl_FragCoord.z,0.,0.,1.);}',
  }),
};
SH.u.sT.value = SH.rt.texture;
const FIGS = [],
  shGL = `uniform sampler2D sT;uniform mat4 sM[4];uniform float sK[4];uniform vec3 sD[4];
float sh1(int i,mat4 M,vec3 w,float bias,float spr){vec4 q=M*vec4(w,1.);vec3 c=q.xyz*.5+.5;if(c.x<.02||c.y<.02||c.x>.98||c.y>.98||c.z>1.)return 0.;vec2 o=vec2(float(i-(i/2)*2),float(i/2))*.5;float an=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.2832,av=0.,k=0.;
for(int j=0;j<5;j++){float r=sqrt((float(j)+.5)/5.)*.045*spr,t=an+float(j)*2.4;vec2 u=clamp(c.xy+vec2(cos(t),sin(t))*r,.003,.997);float d=texture2D(sT,o+u*.5).r;if(d<c.z-bias){av+=d;k+=1.;}}if(k<.5)return 0.;
float pen=clamp((c.z-av/k)*1.1,.0035,.05)*spr,h=0.;for(int j=0;j<9;j++){float r=sqrt((float(j)+.5)/9.)*pen,t=an+float(j)*2.4;vec2 u=clamp(c.xy+vec2(cos(t),sin(t))*r,.003,.997);h+=step(texture2D(sT,o+u*.5).r,c.z-bias);}return h/9.;}
`;
const chLit = (slot) => (s) => {
  Object.assign(s.uniforms, LU, SH.u, { me: slot });
  s.vertexShader = s.vertexShader
    .replace('#include <common>', '#include <common>\nattribute float ao;varying float vAO;varying vec3 vWP;')
    .replace('#include <project_vertex>', '#include <project_vertex>\nvAO=ao;vWP=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader = s.fragmentShader
    .replace(
      '#include <common>',
      '#include <common>\nvarying vec3 vWP;varying float vAO;uniform vec4 rl[14];uniform vec3 rc[14];uniform vec3 amb;uniform int me;' +
        shGL,
    )
    .replace(
      '#include <normal_fragment_maps>',
      `vec4 nt=texture2D(normalMap,vNormalMapUv);vec2 nxy=(nt.xy*2.-1.)*normalScale;normal=normalize(tbn*vec3(nxy,sqrt(max(.06,1.-dot(nxy,nxy)))));float gloss=nt.z;`,
    )
    .replace(
      '#include <lights_fragment_end>',
      `#include <lights_fragment_end>
vec3 wn=inverseTransformDirection(normal,viewMatrix),vd=inverseTransformDirection(vec3(0.,0.,1.),viewMatrix),sp=vec3(0.),rim=vec3(0.),L=vec3(0.);
float skin=smoothstep(.06,.24,diffuseColor.r-diffuseColor.b)*smoothstep(.16,.36,diffuseColor.r),ao=mix(vAO,1.,.12),rg=mix(.74,.30,gloss),a2=rg*rg*rg*rg,nv=max(.05,dot(wn,vd));vec3 wr=mix(vec3(.10),vec3(.46,.24,.17),skin);
float sd=0.;for(int i=0;i<4;i++)if(i==me){sd=sh1(i,sM[i],vWP+wn*.22,.0055,.55)*sK[i];}vec3 kd=vec3(0.,0.,1.);for(int i=0;i<4;i++)if(i==me)kd=sD[i];
for(int i=0;i<14;i++){vec3 d=rl[i].xyz-vWP;float r2=dot(d,d);vec3 l=d/sqrt(r2);vec3 c=rc[i]/(r2+60.)*(1.-sd*smoothstep(-.1,.7,dot(l,kd)));float n=dot(wn,l);vec3 nl=max(vec3(0.),(vec3(n)+wr)/(1.+wr));L+=c*nl*nl*(1.6-.6*nl);vec3 hv=normalize(l+vd);float nh=max(0.,dot(wn,hv)),q=nh*nh*(a2-1.)+1.;sp+=c*max(0.,n)*a2/(3.1416*q*q)*(.045+.55*pow(1.-max(0.,dot(hv,vd)),5.))/(max(.08,nv)*.6+.4);rim+=c*max(0.,n*.6+.4);}
L*=1.36;float mx=max(L.r,max(L.g,L.b));L*=1.75/(1.+mx);float mr=max(rim.r,max(rim.g,rim.b));rim/=(1.+mr);float ms=max(sp.r,max(sp.g,sp.b));sp/=(1.+ms*.6);float f=pow(1.-nv,3.);
vec3 am=amb*(.65+.55*wn.z)*1.25;reflectedLight.indirectDiffuse+=diffuseColor.rgb*(am*ao*ao+L*mix(.42,1.,ao)*mix(vec3(1.),vec3(1.06,.98,.95),skin))+(rim*f*.34+sp*.95)*ao;`,
    );
};
const AN = (() => {
    const D = {},
      bin = (h) => {
        const u = b64(h);
        return new Int16Array(u);
      };
    for (const g in A.anim.clips) {
      D[g] = {};
      for (const k in A.anim.clips[g]) {
        const c = A.anim.clips[g][k];
        D[g][k] = { ...c, q: bin(c.q) };
      }
    }
    return { b: A.anim.bones, c: D };
  })(),
  NB = AN.b.length,
  BI = (n) => AN.b.indexOf('Bip01 ' + n),
  ARM = AN.b.map((n) => (/ R (Clav|Upper|Fore|Hand|Finger)/.test(n) ? 1 : 0));
const CH = {};
function charGeo(id) {
  if (CH[id]) return CH[id];
  const m = A.ch[id],
    b = b64(m.b),
    n = m.nv;
  let o = 0;
  const q = new Uint16Array(b, 0, n * 3);
  o += n * 6;
  const uq = new Uint16Array(b, o, n * 2);
  o += n * 4;
  const ix = new Uint16Array(b, o, m.nf);
  o += m.nf * 2;
  const si = new Uint8Array(b, o, n * 4);
  o += n * 4;
  const sw = new Uint8Array(b, o, n * 4);
  o += n * 4;
  const no = new Int8Array(b, o, n * 3);
  o += n * 3;
  const ao = new Uint8Array(b, o, n),
    p = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) p[i] = m.lo[i % 3] + (q[i] / 65535) * (m.hi[i % 3] - m.lo[i % 3]);
  const g = new T.BufferGeometry();
  g.setAttribute('position', new T.BufferAttribute(p, 3));
  g.setAttribute(
    'normal',
    new T.BufferAttribute(
      Float32Array.from(no, (v) => v / 127),
      3,
    ),
  );
  g.setAttribute('uv', new T.BufferAttribute(uq, 2, true));
  g.setAttribute('ao', new T.BufferAttribute(ao, 1, true));
  g.setAttribute('skinIndex', new T.Uint16BufferAttribute(Array.from(si), 4));
  g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true));
  g.setIndex(new T.BufferAttribute(ix, 1));
  const tx = (u, c) => {
    const t = new T.Texture(),
      i = new Image();
    if (c) t.colorSpace = T.SRGBColorSpace;
    t.anisotropy = 8;
    i.onload = () => {
      t.image = i;
      t.needsUpdate = true;
    };
    i.src = u;
    return t;
  };
  return (CH[id] = { g, m, c: tx(m.c, 1), n: tx(m.n) });
}
const blob = (() => {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const x = c.getContext('2d'),
    g = x.createRadialGradient(32, 32, 2, 32, 32, 32);
  g.addColorStop(0, 'rgba(0,0,0,.62)');
  g.addColorStop(1, 'rgba(0,0,0,0)');
  x.fillStyle = g;
  x.fillRect(0, 0, 64, 64);
  return new T.MeshBasicMaterial({ map: new T.CanvasTexture(c), transparent: true, depthWrite: false });
})();
const q1 = new T.Quaternion(),
  q2 = new T.Quaternion(),
  q3 = new T.Quaternion(),
  ZA = new T.Vector3(0, 0, 1),
  smp = (c, i, f, o) => {
    const k = c.n,
      x = (f % 1) * k,
      a = x | 0,
      b = (a + 1) % k,
      t = x - a,
      A0 = (a * NB + i) * 4,
      B0 = (b * NB + i) * 4,
      Q = c.q;
    let s = Q[A0] * Q[B0] + Q[A0 + 1] * Q[B0 + 1] + Q[A0 + 2] * Q[B0 + 2] + Q[A0 + 3] * Q[B0 + 3] < 0 ? -1 : 1;
    return o
      .set(
        Q[A0] + (Q[B0] * s - Q[A0]) * t,
        Q[A0 + 1] + (Q[B0 + 1] * s - Q[A0 + 1]) * t,
        Q[A0 + 2] + (Q[B0 + 2] * s - Q[A0 + 2]) * t,
        Q[A0 + 3] + (Q[B0 + 3] * s - Q[A0 + 3]) * t,
      )
      .normalize();
  },
  nlp = (a, b, t) => {
    const s = a.dot(b) < 0 ? -1 : 1;
    return a.set(a.x + (b.x * s - a.x) * t, a.y + (b.y * s - a.y) * t, a.z + (b.z * s - a.z) * t, a.w + (b.w * s - a.w) * t).normalize();
  };
const OBROT = 10,
  EU = new T.Euler();
class Fig {
  constructor(id) {
    const G = charGeo(id),
      m = G.m;
    this.id = id;
    this.cl = AN.c[m.g];
    this.dz = m.dz;
    this.o = new T.Group();
    this.slot = { value: 0 };
    const bs = (this.bn = AN.b.map((n, i) => {
      const b = new T.Bone(),
        l = m.loc[i];
      b.position.set(l[0], l[1], l[2]);
      b.quaternion.set(l[3], l[4], l[5], l[6]);
      return b;
    }));
    this.rest = bs.map((b) => b.quaternion.clone());
    bs.forEach((b, i) => {
      if (m.par[i] >= 0) bs[m.par[i]].add(b);
    });
    this.par = m.par;
    const mt = new T.MeshLambertMaterial({
      map: G.c,
      normalMap: G.n,
      normalScale: new T.Vector2(1.1, 1.1),
      side: T.DoubleSide,
      alphaTest: 0.42,
    });
    mt.onBeforeCompile = chLit(this.slot);
    mt.customProgramCacheKey = () => 'fig';
    const s = new T.SkinnedMesh(G.g, mt);
    s.add(bs[0]);
    bs[0].updateMatrixWorld(true);
    s.bind(new T.Skeleton(bs));
    s.frustumCulled = false;
    s.castShadow = true;
    s.renderOrder = 3;
    this.m = s;
    this.o.add(s);
    const d = new T.Mesh(new T.PlaneGeometry(8, 6.4), blob);
    d.position.z = 0.35;
    d.renderOrder = 2;
    this.o.add(d);
    this.cienStop = d;
    if (m.lamp) {
      const g = (this.fl = new T.Group()),
        l = m.lamp,
        k = (c, a, h, y) => {
          const e = new T.Mesh(new T.CylinderGeometry(a * 0.86, a, h, 14), new T.MeshBasicMaterial({ color: c }));
          e.position.y = y;
          e.renderOrder = 3;
          g.add(e);
        };
      k(0x17161a, 0.17, 1.7, -0.45);
      k(0x2c2a2e, 0.28, 0.42, -1.4);
      k(0xfff0c8, 0.22, 0.05, -1.62);
      g.position.set(l[0], l[1], l[2]);
      g.quaternion.set(l[3], l[4], l[5], l[6]);
      bs[BI('R Hand')].add(g);
      g.visible = false;
    }
    this.ph = 0;
    this.u = Math.random();
    this.tu = Math.random();
    this.sp = 0;
    this.w = 0;
    this.tw = 0;
    this.tk = 0;
    this.ang = 0;
    this.to = 0;
    this.hd = 0;
    this.pose = 'idle';
    this.av = this.hv = this.sp0 = this.rozp = this.prze = this.kiw = 0;
    this.fz = Math.random() * 6.28;
    this.kd = new T.Vector3(0, 0, 1);
    this.kk = 0;
    S.add(this.o);
    FIGS.push(this);
  }
  at(x, y, z = 0, r = 0) {
    this.o.position.set(x, y, z);
    this.ang = this.to = r;
    this.av = 0;
    return this;
  }
  face(x, y) {
    this.to = Math.atan2(x - this.o.position.x, -(y - this.o.position.y));
  }
  tick(dt, t, sch) {
    const d = ((((this.to - this.ang + Math.PI) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI)) - Math.PI;
    // obrót jak na sprężynie: ciało rusza łagodnie i łagodnie hamuje
    this.av += (d * OBROT * OBROT - 2 * OBROT * this.av) * dt;
    this.ang += this.av * dt;
    const lie = this.pose == 'lie';
    if (lie) {
      this.o.rotation.order = 'ZYX';
      this.o.rotation.set(-Math.PI / 2, 0, this.ang);
    } else this.o.rotation.z = this.ang;
    const C = this.cl,
      ap = (a, b, k) => lerp(a, b, Math.min(1, dt * k)),
      w = (this.w = ap(this.w, this.sp ? (sch ? 1 : clamp(this.sp / 9, 0.45, 1)) : 0, 7)),
      tw = (this.tw = ap(this.tw, this.say && !this.sp ? 1 : 0, 3.5)),
      tk = (this.tk = ap(this.tk, this.torch ? 1 : 0, 7)),
      W = C.walk;
    // na schodach fazę kroku wyznaczają stopnie
    // (osobno, bo fazaSchodow sama zmienia this.ph)
    const naStopniach = this.fazaSchodow(sch, dt);
    this.ph += ((dt * this.sp) / (W.s * 10)) * 2 * Math.PI * (1 - naStopniach);
    const wf = (((this.ph / 2 / Math.PI) % 1) + 1) % 1, // faza bywa ujemna na schodach
      base = (this.pose == 'sit' && C.sit) || (this.pose == 'push' && C.push) || C.idle,
      tc = C.talk;
    this.u = (this.u + dt / base.d) % 1;
    this.tu = (this.tu + dt / tc.d) % 1;
    const sit = base == C.sit,
      one = base.n == 1,
      uf = one ? 0 : this.u,
      B = this.bn;
    for (let i = 0; i < NB; i++) {
      const q = smp(base, i, uf, q1);
      if (!sit && !one) {
        if (tw > 0.01) nlp(q, smp(tc, i, this.tu, q2), tw);
        if (w > 0.01) nlp(q, smp(W, i, wf, q2), w);
      }
      if ((lie || this.pose == 'fall') && i > 0) nlp(q, this.rest[i], lie ? 0.75 : 0.85);
      if (ARM[i] && tk > 0.01) nlp(q, smp(C.torch, i, 0, q2), tk * (0.96 - 0.1 * w));
      B[i].quaternion.copy(q);
    }
    const P = (c, f, k) => {
        const x = (f % 1) * c.n,
          a = x | 0,
          b = (a + 1) % c.n;
        return lerp(c.p[a][k], c.p[b][k], x - a);
      },
      nm = base == C.idle ? 'idle' : sit ? 'sit' : 'push',
      pz = [0, 1, 2].map((k) => lerp(P(base, uf, k), P(W, wf, k), sit || one ? 0 : w) * 10);
    pz[2] += lerp(this.dz[nm], this.dz.walk, sit || one ? 0 : w) * 10;
    B[0].position.set(...pz);
    // spojrzenie: obrót szyi i głowy wokół osi pionowej ciała
    const hc = this.lk == null ? 0 : clamp(this.lk, -0.95, 0.95);
    this.hv += ((hc - this.hd) * 42 - 13 * this.hv) * dt;
    this.hd += this.hv * dt;
    if (!lie && this.pose != 'fall') this.zycie(dt, t, w, tw);
    if (Math.abs(this.hd) > 0.01 && !lie) {
      q3.identity();
      const nk = BI('Neck'),
        h = BI('Head'),
        ch = [];
      for (let i = this.par[nk]; i >= 0; i = this.par[i]) ch.unshift(i);
      for (const i of ch) q3.multiply(B[i].quaternion);
      for (const [i, a] of [
        [nk, 0.35],
        [h, 0.65],
      ]) {
        const pw = q3.clone();
        q2.setFromAxisAngle(ZA, this.hd * a);
        B[i].quaternion.premultiply(pw).premultiply(q2).premultiply(pw.invert());
        q3.multiply(B[i].quaternion);
      }
    }
    if (this.fl) this.fl.visible = tk > 0.35;
    if (sch || this.sto?.F.length) this.stopy(dt, sch);
    this.cienStop.visible = !sch || sch.k < 0.3;
  }
  // drobny ruch, którego nie ma w nagraniu: oddech, przechył w zakręcie, pochylenie przy ruszaniu, kiwanie głową
  zycie(dt, t, w, tw) {
    const k = Math.min(1, dt * 5),
      f = this.fz;
    this.rozp = lerp(this.rozp, clamp((this.sp - this.sp0) / Math.max(dt, 0.004) / 40, -1, 1), Math.min(1, dt * 6));
    this.sp0 = this.sp;
    this.prze = lerp(this.prze, clamp(-this.av * 0.035, -0.09, 0.09) * w, k);
    const glos = this.say ? USTA.sila : 0;
    this.kiw = lerp(this.kiw, glos * 0.11 * tw + (this.slucha ? 0.045 * Math.max(0, Math.sin(t * 1.9 + f) * Math.sin(t * 0.43 + f * 2)) : 0), Math.min(1, dt * 8));
    const odd = Math.sin(t * 1.55 + f),
      pr = 0.016 * odd * (1 - w * 0.6) + this.rozp * 0.07 + w * 0.02,
      bok = this.prze + 0.018 * Math.sin(t * 0.37 + f * 3) * (1 - w);
    this.dokrec('Spine1', pr, bok);
    this.dokrec('Neck', this.kiw - pr * 0.7, -bok * 0.6);
  }
  // obraca kość względem osi ciała: p do przodu, b na bok
  dokrec(n, p, b) {
    const j = BI(n),
      B = this.bn;
    q3.identity();
    for (let i = this.par[j]; i >= 0; i = this.par[i]) q3.premultiply(B[i].quaternion);
    q2.setFromEuler(EU.set(p, b, 0));
    const pw = q3.clone();
    B[j].quaternion.premultiply(pw).premultiply(q2).premultiply(pw.invert());
  }
  kill() {
    S.remove(this.o);
    FIGS.splice(FIGS.indexOf(this), 1);
  }
}
// główne światło dla figury i jej mapa cienia
const shv = new T.Vector3(),
  shd = new T.Vector3();
function shadows(dt) {
  const L = FIGS.filter((f) => f.o.visible)
    .sort((a, b) => (b == hero) - (a == hero) || a.o.position.distanceToSquared(look) - b.o.position.distanceToSquared(look))
    .slice(0, 4);
  SH.u.sK.value = [0, 0, 0, 0];
  const rt = R.getRenderTarget(),
    cc = R.getClearColor(new T.Color()),
    ca = R.getClearAlpha(),
    am = R.shadowMap.enabled;
  R.shadowMap.enabled = false;
  R.setRenderTarget(SH.rt);
  R.setClearColor(0xffffff, 1);
  SH.rt.scissorTest = false;
  SH.rt.viewport.set(0, 0, 1024, 1024);
  R.clear();
  R.autoClear = false;
  S.overrideMaterial = SH.mt;
  for (const f of FIGS) {
    f.m.layers.disable(9);
    f.slot.value = -1;
  }
  L.forEach((f, i) => {
    const p = f.o.position;
    shd.set(0, 0, 0);
    let sum = 1e-6;
    LU.rl.value.forEach((l, j) => {
      const c = LU.rc.value[j];
      shv.set(l.x - p.x, l.y - p.y, l.z - p.z - 9);
      const r2 = shv.lengthSq(),
        w = (c.x * 0.3 + c.y * 0.59 + c.z * 0.11) / (r2 + 60);
      sum += w;
      shd.addScaledVector(shv.normalize(), w);
    });
    const co = Math.min(1, shd.length() / sum);
    shd.normalize();
    if (shd.z < 0.55) {
      shd.z = 0.55;
      const h = Math.hypot(shd.x, shd.y) || 1,
        k = Math.sqrt(1 - 0.3025) / h;
      shd.x *= k;
      shd.y *= k;
    }
    if (!f.kk) {
      f.kd.copy(shd);
      f.kk = co;
    } else {
      f.kd.lerp(shd, Math.min(1, dt * 5)).normalize();
      f.kk = lerp(f.kk, co, Math.min(1, dt * 5));
    }
    const c = SH.cam;
    c.up.set(0, 0, 1);
    c.position.set(p.x, p.y, p.z + 8).addScaledVector(f.kd, 45);
    c.lookAt(p.x, p.y, p.z + 8);
    c.updateMatrixWorld(true);
    SH.u.sM.value[i].multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse);
    SH.u.sK.value[i] = clamp(f.kk * 1.5, 0.35, 1);
    SH.u.sD.value[i].copy(f.kd);
    f.slot.value = i;
    f.m.layers.enable(9);
    c.layers.set(9);
    const x = (i % 2) * 512,
      y = ((i / 2) | 0) * 512;
    SH.rt.viewport.set(x, y, 512, 512);
    SH.rt.scissor.set(x, y, 512, 512);
    SH.rt.scissorTest = true;
    R.setRenderTarget(SH.rt);
    R.render(S, c);
    f.m.layers.disable(9);
  });
  SH.rt.scissorTest = false;
  S.overrideMaterial = null;
  R.autoClear = true;
  R.setRenderTarget(rt);
  R.setClearColor(cc, ca);
  R.shadowMap.enabled = am;
}
const floorSh = new T.ShaderMaterial({
  uniforms: SH.u,
  transparent: true,
  depthWrite: false,
  side: T.DoubleSide,
  polygonOffset: true,
  polygonOffsetFactor: 0.6,
  polygonOffsetUnits: 1,
  vertexShader: 'varying vec3 w;void main(){w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:
    'varying vec3 w;' +
    shGL +
    'void main(){vec3 n=normalize(cross(dFdx(w),dFdy(w)));float t=1.;for(int i=0;i<4;i++){if(sK[i]>0.){float f=smoothstep(.02,.3,abs(dot(n,sD[i])));if(f>0.)t*=1.-sh1(i,sM[i],w,.004,1.)*sK[i]*f*.74;}}if(t>.995)discard;gl_FragColor=vec4(0.,0.,0.,1.-t);}',
});
