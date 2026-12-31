const $ = (s) => document.querySelector(s),
  wait = (ms) => new Promise((r) => setTimeout(r, ms * (window.FAST ? 0.02 : 1))),
  clamp = (v, a, b) => Math.min(b, Math.max(a, v)),
  lerp = (a, b, t) => a + (b - a) * t;
const b64 = (s) => {
  const b = atob(s),
    u = new Uint8Array(b.length);
  for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
  return u.buffer;
};
let T;
for (const u of [
  'https://cdn.jsdelivr.net/npm/three@0.185.1/build/three.module.min.js',
  'https://unpkg.com/three@0.185.1/build/three.module.min.js',
])
  try {
    T = await import(u);
    break;
  } catch (e) {}
if (!T) {
  $('#start').textContent = 'Brak połączenia, odśwież stronę';
  throw 'three';
}
const cv = $('#c'),
  R = new T.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' });
R.outputColorSpace = T.SRGBColorSpace;
R.shadowMap.enabled = true;
R.shadowMap.type = T.PCFShadowMap;
R.setClearColor(0x010304);
const S = new T.Scene(),
  AZ = Math.PI / 4,
  EL = (38 * Math.PI) / 180,
  V = new T.Vector3(Math.sin(AZ) * Math.cos(EL), -Math.cos(AZ) * Math.cos(EL), Math.sin(EL)),
  RT = new T.Vector3(Math.cos(AZ), Math.sin(AZ), 0),
  UP = new T.Vector3().crossVectors(V, RT),
  Q = new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(RT, UP, V));
const cam = new T.OrthographicCamera(-1, 1, 1, -1, 1, 1400);
cam.quaternion.copy(Q);
const spot = new T.SpotLight(0xe6f2ff, 0, 150, 0.4, 0.7, 1);
spot.castShadow = true;
spot.shadow.mapSize.set(1024, 1024);
spot.shadow.camera.near = 3;
spot.shadow.bias = -0.002;
spot.shadow.normalBias = 0.3;
S.add(spot, spot.target);
