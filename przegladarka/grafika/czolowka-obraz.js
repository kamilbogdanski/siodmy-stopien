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
      `precision highp float;varying vec2 v;uniform sampler2D a,b,z,g;uniform vec4 c;uniform vec2 par;uniform float t,mx,k,rain,face,zoom,asp,flash;
float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}
float rn(vec2 u,float s,float sp,float w){u.x+=u.y*.09;vec2 q=vec2(u.x*s,u.y*s*.055+t*sp);float cx=floor(q.x);q.y+=h(vec2(cx,3.))*37.;float cy=floor(q.y),r=h(vec2(cx,cy));if(r<.55)return 0.;vec2 f=vec2(fract(q.x),fract(q.y));return smoothstep(w,0.,abs(f.x-.2-.6*h(vec2(cx,cy+9.))))*smoothstep(0.,.2,f.y)*smoothstep(.75,.2,f.y);}
void main(){vec2 u=c.xy+(vec2(v.x,1.-v.y)-.5)*c.zw/zoom;vec2 m=vec2(.5);float d=.5;vec2 q=u;for(int i=0;i<7;i++){d=face>.5?texture2D(a,q).a:texture2D(z,q).r;q=u-(par+(u-c.xy)*(zoom-1.)*.13)*(d-.35);}
q=clamp(q,.002,.998);vec4 A=texture2D(a,q),B=texture2D(b,q);vec3 o;if(face>.5){vec2 w=u+par*.4;float sl=smoothstep(-.35,.55,sin(w.y*62.+w.x*2.));vec3 bg=mix(vec3(.05,.20,.24),vec3(.30,.05,.14),smoothstep(.55,.95,w.x))*sl*smoothstep(.36,.62,w.x)*smoothstep(1.05,.8,w.x)*smoothstep(.05,.3,w.y)*smoothstep(.98,.6,w.y)*.85+vec3(.010,.014,.018);vec4 m4=mix(A,B,mx);o=mix(bg,m4.rgb,m4.a);}else o=mix(A.rgb,B.rgb,mx);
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
  for (const n of ['c', 'par', 't', 'mx', 'k', 'rain', 'face', 'zoom', 'asp', 'flash', 'a', 'b', 'z', 'g']) u[n] = U(n);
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
    twarz: ['t_cien', 't_swiatlo', 'biuro_z', 0.31],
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
    gl.uniform4f(u.c, cx, cy, vw, vh);
    const gk = cur.n == 'twarz' ? 1 : 0.38;
    gl.uniform2f(u.par, gk * (f.dx || 0) + (cur.mouse ? mo[0] * 0.022 : 0), gk * (f.dy || 0) + (cur.mouse ? mo[1] * 0.014 : 0));
    gl.uniform1f(u.t, (now / 1000) % 600);
    gl.uniform1f(u.mx, f.mx || 0);
    gl.uniform1f(u.k, f.k ?? 1);
    gl.uniform1f(u.rain, f.rain || 0);
    gl.uniform1f(u.face, cur.n == 'twarz' ? 1 : 0);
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
