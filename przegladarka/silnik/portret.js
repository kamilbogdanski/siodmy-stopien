// ── ruchoma twarz w rozmowie ──
// Portret to jedno zdjęcie plus arkusz z ułożeniami ust i powiek (mimika.webp) i mapa głębi (glebia.webp).
// Usta idą za nagraniem (usta.json), a bez głosu za literami tekstu. Reszta to mruganie, oddech i drobny ruch głowy.
const USTA = { sila: 0 };
const PORTRET = (() => {
  const cv = $('#por'),
    gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
  if (!gl) return { pokaz() {}, mow() {}, schowaj() {}, tik() {} };
  const FRAG = `precision highp float;varying vec2 v;uniform sampler2D a,m,g;uniform vec4 ru,ro,ust;uniform vec3 oko;uniform vec2 ob,skret;uniform vec4 gl;uniform float odd,mig,ziarno;
float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5453);}
vec4 warstwa(vec2 q,vec4 r,float nr,float w0,float w1,vec2 kom){vec2 t=(q-r.xy)/r.zw;if(t.x<=0.||t.y<=0.||t.x>=1.||t.y>=1.)return vec4(0.);
vec2 k=vec2(mod(nr,4.),floor(nr/4.));vec3 c=texture2D(m,vec2((k.x+mix(.004,.996,t.x))*.25,w0+(k.y+mix(.006,.994,t.y))*w1)).rgb;
vec2 d=abs(t-.5)*2.;return vec4(c,smoothstep(1.,.66,d.x)*smoothstep(1.,.62,d.y));}
void main(){vec2 p=vec2(v.x,1.-v.y);
// oddech podnosi ramiona, głowa obraca się wokół szyi
float gla=smoothstep(gl.w+.07,gl.w-.13,p.y);p.y+=odd*.0035*smoothstep(.35,.8,p.y);p.x=mix(p.x,.5+(p.x-.5)*(1.-odd*.004),smoothstep(.5,.9,p.y));
vec2 o=p-vec2(gl.x,gl.w);o.x*=.8;float s=sin(skret.x*gla),c=cos(skret.x*gla);o=vec2(c*o.x-s*o.y,s*o.x+c*o.y);o.x/=.8;p=o+vec2(gl.x,gl.w);p.y-=skret.y*gla;
vec2 q=p;for(int i=0;i<4;i++){float d=texture2D(g,q).r;q=p-ob*(d-.45)*mix(.25,1.,gla);}
q=clamp(q,.001,.999);vec4 A=texture2D(a,q);vec3 b=A.rgb/max(A.a,.003);
vec4 u1=warstwa(q,ru,ust.x,0.,.25,vec2(0.)),u2=warstwa(q,ru,ust.y,0.,.25,vec2(0.));b=mix(b,mix(u1.rgb,u2.rgb,ust.z),u1.a);
vec4 o1=warstwa(q,ro,oko.x,.5,.25,vec2(0.)),o2=warstwa(q,ro,oko.y,.5,.25,vec2(0.));b=mix(b,mix(o1.rgb,o2.rgb,oko.z),o1.a);
b*=mig*(1.-.35*smoothstep(.62,.95,1.-v.y));b+=(h(floor(v*900.)+ziarno)-.5)*.035;float e=dot(b,vec3(.3,.59,.11));b=mix(vec3(e),b,.92);b=(b-.5)*1.05+.5;
float al=A.a*(1.-smoothstep(.76,1.,1.-v.y))*smoothstep(0.,.05,v.x)*smoothstep(1.,.95,v.x);gl_FragColor=vec4(clamp(b,0.,1.)*al,al);}`;
  const P = gl.createProgram();
  for (const [t, s] of [
    [gl.VERTEX_SHADER, 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}'],
    [gl.FRAGMENT_SHADER, FRAG],
  ]) {
    const o = gl.createShader(t);
    gl.shaderSource(o, s);
    gl.compileShader(o);
    if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o));
    gl.attachShader(P, o);
  }
  gl.linkProgram(P);
  gl.useProgram(P);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.bindAttribLocation(P, 0, 'p');
  gl.vertexAttribPointer(gl.getAttribLocation(P, 'p'), 2, gl.FLOAT, false, 0, 0);
  const u = {};
  for (const n of ['a', 'm', 'g', 'ru', 'ro', 'ust', 'oko', 'ob', 'skret', 'gl', 'odd', 'mig', 'ziarno']) u[n] = gl.getUniformLocation(P, n);
  ['a', 'm', 'g'].forEach((n, i) => gl.uniform1i(u[n], i));
  const TX = {};
  const tx = (src, pre) =>
    new Promise((r) => {
      const i = new Image();
      i.onload = () => {
        const t = gl.createTexture();
        gl.activeTexture(gl.TEXTURE7);
        gl.bindTexture(gl.TEXTURE_2D, t);
        gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, pre);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, i);
        for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE);
        for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.LINEAR);
        r(t);
      };
      i.src = src;
    });
  const wez = (id) => (TX[id] ??= Promise.all([tx(A.por[id], true), tx(A.mim[id].a, false), tx(A.mim[id].g, false)]).then((t) => (TX[id].t = t)));
  let id = '',
    slad = '', // kolejne ułożenia ust, gdy nie ma nagrania
    t0 = 0,
    czyj = '',
    mowi = false,
    ua = 0,
    ub = 0,
    uk = 1,
    oa = 0,
    ob_ = 0,
    ok = 1,
    nast = 2, // kiedy następne mrugnięcie
    etap = 0,
    bok = 0,
    bokDo = 0,
    gx = 0,
    gy = 0,
    gr = 0,
    akc = 0,
    cz = 0;
  // litery -> ułożenia ust, 15 liter na sekundę
  const LIT = { a: 3, ą: 2, e: 4, ę: 4, i: 4, y: 1, o: 5, ó: 5, u: 5, m: 0, b: 0, p: 0, f: 6, w: 6, s: 6, z: 6, ś: 6, ż: 6, ź: 6, c: 6, ć: 6 };
  const zLiter = (t) => [...t.toLowerCase()].map((c) => LIT[c] ?? (/\p{L}/u.test(c) ? 1 : 0)).join('');
  function doUst(n) {
    if (n == ub) return;
    if (uk > 0.5) ua = ub;
    ub = n;
    uk = 0;
  }
  function doOczu(n) {
    oa = ob_;
    ob_ = n;
    ok = 0;
  }
  function tik(dt) {
    if (!id || cv.classList.contains('off')) {
      USTA.sila = lerp(USTA.sila, 0, Math.min(1, dt * 8));
      if (!id) return;
    }
    const T = TX[id]?.t;
    if (!T) return;
    cz += dt;
    // usta
    let n = 0;
    if (mowi) {
      const g = GL.teraz();
      if (g && g.w == czyj) n = +(A.usta[g.k]?.[Math.floor((g.t + 0.03) * 20)] ?? 0);
      else if (!GL.on) n = +(slad[Math.floor((cz - t0) * 15)] ?? 0);
    }
    doUst(n);
    uk = Math.min(1, uk + dt * 15);
    USTA.sila = lerp(USTA.sila, [0, 0.35, 0.7, 1, 0.7, 0.55, 0.3][n], Math.min(1, dt * 10));
    akc = lerp(akc, USTA.sila, Math.min(1, dt * 3));
    // powieki: szybkie zamknięcie, wolniejsze otwarcie, czasem dwa razy z rzędu
    nast -= dt;
    ok = Math.min(1, ok + dt * (ob_ == 2 ? 16 : 9));
    if (nast <= 0) {
      if (etap == 0) {
        doOczu(1);
        etap = 1;
        nast = 0.05;
      } else if (etap == 1) {
        doOczu(2);
        etap = 2;
        nast = 0.09;
      } else if (etap == 2) {
        doOczu(1);
        etap = 3;
        nast = 0.07;
      } else if (etap == 3) {
        doOczu(0);
        etap = 0;
        nast = Math.random() < 0.18 ? 0.25 : 2 + Math.random() * 3.6;
        if (!mowi && Math.random() < 0.3) {
          // spojrzenie w bok i z powrotem
          etap = 4;
          nast = 0.4 + Math.random();
        } else if (mowi && Math.random() < 0.35) {
          etap = 6;
          nast = 0.2;
        }
      } else if (etap == 4) {
        doOczu(Math.random() < 0.6 ? 3 : 4);
        etap = 5;
        nast = 0.7 + Math.random() * 1.1;
      } else if (etap == 6) {
        doOczu(5); // uniesione brwi przy ważnym słowie
        etap = 5;
        nast = 0.6 + Math.random() * 0.5;
      } else {
        doOczu(0);
        etap = 0;
        nast = 1.5 + Math.random() * 2.5;
      }
    }
    // głowa
    const s = SPOKOJNIE ? 0 : 1,
      z = id.length * 1.7;
    if (Math.random() < dt * 0.35) bokDo = Math.random() * 2 - 1;
    bok = lerp(bok, bokDo, Math.min(1, dt * 1.6));
    gx = lerp(gx, 0.011 * Math.sin(cz * 0.47 + z) + 0.012 * bok + 0.006 * Math.sin(cz * 2.3) * akc, Math.min(1, dt * 5));
    gy = lerp(gy, 0.006 * Math.sin(cz * 0.61 + z * 2) + 0.016 * (USTA.sila - 0.3) * (mowi ? 1 : 0), Math.min(1, dt * 5));
    gr = lerp(gr, 0.014 * Math.sin(cz * 0.33 + z) + 0.016 * bok, Math.min(1, dt * 3));
    const M = A.mim[id],
      w = Math.round(cv.clientWidth * Math.min(devicePixelRatio || 1, 2)) || 400,
      hh = Math.round((w * 950) / 760);
    if (cv.width != w) {
      cv.width = w;
      cv.height = hh;
    }
    gl.viewport(0, 0, w, hh);
    T.forEach((t, i) => {
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.bindTexture(gl.TEXTURE_2D, t);
    });
    gl.uniform4fv(u.ru, M.usta);
    gl.uniform4fv(u.ro, M.oczy);
    gl.uniform4f(u.ust, ua, ub, gladko(0, 1, uk), 0);
    gl.uniform3f(u.oko, oa, ob_, gladko(0, 1, ok));
    gl.uniform2f(u.ob, gx * s, gy * s);
    gl.uniform2f(u.skret, gr * s, 0.004 * Math.sin(cz * 0.9) * s);
    gl.uniform4f(u.gl, M.szyja[0], 0, 0, M.szyja[1]);
    gl.uniform1f(u.odd, Math.sin(cz * 1.5) * s);
    gl.uniform1f(u.mig, 1 + 0.025 * Math.sin(cz * 1.9) * Math.sin(cz * 7.3));
    gl.uniform1f(u.ziarno, Math.floor(cz * 18) % 97);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  return {
    tik,
    get id() {
      return id;
    },
    pokaz(n) {
      if (n == id) return;
      id = n;
      ua = ub = oa = ob_ = etap = 0;
      nast = 1.2 + Math.random() * 2;
      wez(n).then(() => n == id && tik(0.001));
    },
    mow(w, t) {
      czyj = w;
      slad = zLiter(t);
      t0 = cz;
      mowi = true;
    },
    schowaj() {
      mowi = false;
    },
  };
})();
