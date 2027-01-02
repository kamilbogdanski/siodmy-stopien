// ── czołówka i menu ──
const film = (() => {
  const cv = $('#film'),
    gl = cv.getContext('webgl', { alpha: false, antialias: false, preserveDrawingBuffer: false });
  if (!gl) return { show() {}, stop() {}, ready: Promise.resolve() };
  const sh = (t, s) => {
      const o = gl.createShader(t);
      gl.shaderSource(o, s);
      gl.compileShader(o);
      return o;
    },
    P = gl.createProgram();
  gl.attachShader(P, sh(gl.VERTEX_SHADER, 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}'));
  gl.attachShader(
    P,
    sh(
      gl.FRAGMENT_SHADER,
      `precision highp float;varying vec2 v;uniform sampler2D a,b,z,g;uniform vec4 c;uniform vec2 par;uniform vec4 dym;uniform float t,mx,k,rain,oddech,babelki,pyl,zoom,asp,flash;
float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}
float rn(vec2 u,float s,float sp,float w){u.x+=u.y*.09;vec2 q=vec2(u.x*s,u.y*s*.055+t*sp);float cx=floor(q.x);q.y+=h(vec2(cx,3.))*37.;float cy=floor(q.y),r=h(vec2(cx,cy));if(r<.55)return 0.;vec2 f=vec2(fract(q.x),fract(q.y));return smoothstep(w,0.,abs(f.x-.2-.6*h(vec2(cx,cy+9.))))*smoothstep(0.,.2,f.y)*smoothstep(.75,.2,f.y);}
float sz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
float fb(vec2 p){return sz(p)*.5+sz(p*2.1+7.)*.3+sz(p*4.3+3.)*.2;}
float tuba(vec2 q,float x){return smoothstep(.072,.05,abs(q.x-x))*smoothstep(.355,.42,q.y)*smoothstep(.765,.70,q.y);}
float kula(vec2 p,float s){vec2 c=floor(p);vec2 f=fract(p)-.5-.3*(vec2(h(c+s),h(c+s+5.))-.5);float r=.05+.11*h(c+s+9.);return h(c+s+2.)<.55?0.:smoothstep(.05,.0,abs(length(f)-r))*.7+smoothstep(.06,.0,length(f+r*.4));}
void main(){vec2 u=c.xy+(vec2(v.x,1.-v.y)-.5)*c.zw/zoom;float d=.5;vec2 q=u;for(int i=0;i<7;i++){d=texture2D(z,q).r;q=u-(par+(u-c.xy)*(zoom-1.)*.13)*(d-.35);}
float postac = smoothstep(0.45, 0.8, d) * oddech;
q += vec2(0.0007 * sin(t * 0.5), 0.0021 * sin(t * 1.45)) * postac;
float w_tubie = 0.0;
if (babelki > 0.0) {
  for (int i = 0; i < 3; i++) {
    float fi = float(i);
    float m = tuba(q, 0.287 + 0.2133 * fi);
    w_tubie += m;
    q += vec2(0.0034 * sin(t * 0.55 + fi * 2.1 + q.y * 4.0), 0.0042 * sin(t * 0.42 + fi * 1.7)) * m * babelki;
  }
}
q = clamp(q, 0.002, 0.998);
vec3 o = mix(texture2D(a,q).rgb, texture2D(b,q).rgb, mx);
if (w_tubie > 0.0) {
  vec2 gg = vec2(q.x * 1.777 + 0.004 * sin(q.y * 40.0 + t), q.y);
  float s = kula(gg * 26.0 + vec2(0.0, t * 1.9), 1.0) * 0.5 + kula(gg * 44.0 + vec2(3.0, t * 2.6), 4.0) * 0.35;
  o += s * w_tubie * babelki * vec3(0.30, 0.62, 0.70) * (0.25 + o);
}
if (dym.z > 0.0) {
  vec2 r = (q - dym.xy) * vec2(1.777, 1.0);
  float wys = -r.y;
  float sr = (sz(vec2(wys * 5.0 - t * 0.45, 1.0)) - 0.5) * max(wys, 0.0) * 1.1;
  float sze = 0.006 + max(wys, 0.0) * dym.w;
  float m = exp(-pow((r.x - sr) / sze, 2.0)) * smoothstep(0.0, 0.02, wys) * smoothstep(0.62, 0.08, wys);
  float n = 1.0 - abs(2.0 * fb(vec2(r.x * 11.0 + wys * 2.0, wys * 6.0 - t * 0.38)) - 1.0);
    o = mix(o, vec3(0.40, 0.50, 0.54), m * n * n * n * dym.z * 0.75);
}
if (pyl > 0.0) {
  vec2 gg = q * vec2(1.777, 1.0) * 17.0 + vec2(t * 0.11 + 0.3 * sin(t * 0.3), t * 0.07);
  vec2 cc = floor(gg);
  vec2 f = fract(gg) - 0.2 - 0.6 * vec2(h(cc), h(cc + 4.0));
  float s = smoothstep(0.055, 0.0, length(f)) * step(0.5, h(cc + 8.0)) * (0.5 + 0.5 * sin(t * 0.9 + 40.0 * h(cc + 2.0)));
  o += s * pyl * (o * 1.6 + 0.03);
}
o*=k;if(rain>0.){vec2 r=vec2(v.x*asp,1.-v.y);float s=rn(r,46.,-2.6,.10)*.5+rn(r+3.1,85.,-2.0,.12)*.3+rn(r+7.7,21.,-3.4,.05)*.45;o+=s*rain*(vec3(.10,.13,.15)+o*.7);}
o+=flash*vec3(.35,.42,.5)*(o+.06);float e=length((v-.5)*vec2(1.05,1.15));o*=1.-smoothstep(.38,.85,e)*.75;gl_FragColor=vec4(o,1.);}`,
    ),
  );
  gl.linkProgram(P);
  if (!gl.getProgramParameter(P, gl.LINK_STATUS)) console.error(gl.getProgramInfoLog(P));
  gl.useProgram(P);
  const bf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, bf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.bindAttribLocation(P, 0, 'p');
  gl.vertexAttribPointer(gl.getAttribLocation(P, 'p'), 2, gl.FLOAT, false, 0, 0);
  const U = (n) => gl.getUniformLocation(P, n),
    u = {};
  for (const n of ['c', 'par', 't', 'mx', 'k', 'rain', 'dym', 'oddech', 'babelki', 'pyl', 'zoom', 'asp', 'flash', 'a', 'b', 'z', 'g']) u[n] = U(n);
  ['a', 'b', 'z', 'g'].forEach((n, i) => gl.uniform1i(u[n], i));
  const TX = {};
  const tx = (k) =>
    TX[k] ||
    (TX[k] = new Promise((r) => {
      const i = new Image();
      i.onload = () => {
        const t = gl.createTexture();
        gl.activeTexture(gl.TEXTURE7);
        gl.bindTexture(gl.TEXTURE_2D, t);
        gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, i);
        for (const [a, b] of [
          [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE],
          [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE],
          [gl.TEXTURE_MIN_FILTER, gl.LINEAR],
          [gl.TEXTURE_MAG_FILTER, gl.LINEAR],
        ])
          gl.texParameteri(gl.TEXTURE_2D, a, b);
        r(t);
      };
      i.onerror = () => r(null);
      i.src = A.film[k];
    }));
  const SH = {
    budka: ['budka', 'budka', 'budka_z', 0.56],
    klatka: ['klatka', 'ciemno', 'klatka_z', 0.55],
    kreda: ['kreda', 'kreda', 'kreda_z', 0.47],
    biuro: ['biuro', 'biuro', 'biuro_z', 0.64],
    miasto: ['miasto', 'miasto', 'miasto_z', 0.5],
    tuby: ['tuby', 'tuby', 'tuby_z', 0.497],
    twarz: ['t_cien', 't_swiatlo', 'twarz_z', 0.31],
  };
  // co żyje w kadrze: dym [skąd x, y, siła, rozchodzenie się], oddech postaci, bąbelki w tubach, pył w świetle
  const ZYCIE = {
    miasto: { oddech: 1.3 },
    tuby: { babelki: 1 },
    budka: { oddech: 1 },
    klatka: { oddech: 1, pyl: 1 },
    kreda: { pyl: 1 },
    biuro: { oddech: 0.8, dym: [0.516, 0.37, 1, 0.16] },
    twarz: { oddech: 1.2, dym: [0.1, 0.98, 0.7, 0.22] },
  };
  let cur = null,
    on = 1,
    t0 = 0,
    ms = [0, 0],
    mo = [0, 0];
  addEventListener('pointermove', (e) => {
    ms = [e.clientX / innerWidth - 0.5, e.clientY / innerHeight - 0.5];
  });
  const ready = Promise.all(Object.keys(A.film).map(tx));
  function draw(now) {
    if (!on) return;
    requestAnimationFrame(draw);
    if (!cur || !cur.tex) return;
    const dp = Math.min(devicePixelRatio || 1, 1.5, Math.sqrt(1.6e6 / Math.max(1, cv.clientWidth * cv.clientHeight))),
      w = (cv.clientWidth * dp) | 0,
      h = (cv.clientHeight * dp) | 0;
    if (!w || !h) return;
    if (cv.width != w || cv.height != h) {
      cv.width = w;
      cv.height = h;
    }
    gl.viewport(0, 0, w, h);
    const s = (now - cur.t) / 1000,
      p = clamp(s / cur.d, 0, 1),
      e = p * p * (3 - 2 * p) * 0.6 + p * 0.4,
      asp = w / h,
      vw = Math.min(1, asp / 1.7778),
      vh = Math.min(1, 1.7778 / asp),
      f = cur.f(s, p, e);
    mo[0] = lerp(mo[0], ms[0], 0.04);
    mo[1] = lerp(mo[1], ms[1], 0.04);
    const z = f.zoom || 1,
      ox = vw / z / 2,
      oy = vh / z / 2,
      cx = clamp(asp < 1.2 ? (f.px ?? cur.S[3]) : 0.5 + (f.x || 0), ox, 1 - ox),
      cy = clamp(0.5 + (f.y || 0), oy, 1 - oy);
    cur.tex.forEach((t, i) => {
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.bindTexture(gl.TEXTURE_2D, t);
    });
    const ZY = ZYCIE[cur.n];
    gl.uniform4f(u.dym, ...(ZY.dym || [0, 0, 0, 0]));
    for (const n of ['oddech', 'babelki', 'pyl']) gl.uniform1f(u[n], ZY[n] || 0);
    gl.uniform4f(u.c, cx, cy, vw, vh);
    const gk = 0.38;
    gl.uniform2f(u.par, gk * (f.dx || 0) + (cur.mouse ? mo[0] * 0.022 : 0), gk * (f.dy || 0) + (cur.mouse ? mo[1] * 0.014 : 0));
    gl.uniform1f(u.t, (now / 1000) % 600);
    gl.uniform1f(u.mx, f.mx || 0);
    gl.uniform1f(u.k, f.k ?? 1);
    gl.uniform1f(u.rain, f.rain || 0);
    gl.uniform1f(u.zoom, z);
    gl.uniform1f(u.asp, asp);
    gl.uniform1f(u.flash, f.flash || 0);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  requestAnimationFrame(draw);
  return {
    ready,
    async show(n, d, f, mouse) {
      const S = SH[n],
        tex = await Promise.all([tx(S[0]), tx(S[1]), tx(S[2]), tx('biuro')]);
      cur = { n, S, tex, d, f, mouse, t: performance.now() };
    },
    black() {
      cur = null;
      gl.clearColor(0, 0, 0, 1);
      gl.clear(gl.COLOR_BUFFER_BIT);
    },
    stop() {
      on = 0;
      gl.getExtension('WEBGL_lose_context')?.loseContext();
    },
  };
})();
const fin = (s, a = 0.7) => clamp(s / a, 0, 1),
  blysk = (s) => Math.max(0, Math.exp(-s * 7) + 0.7 * Math.exp(-Math.abs(s - 0.22) * 14) - 0.02);
const lampa = (t) => 1 + 0.035 * Math.sin(t * 9.1) * Math.sin(t * 2.3) - (Math.sin(t * 0.7) > 0.985 ? 0.12 : 0);
