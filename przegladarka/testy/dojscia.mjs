// czy z wejścia da się dojść do każdego punktu we wszystkich miejscach: node dojscia.mjs <folder gry> [miejsce,miejsce]
import fs from 'node:fs';
const R = process.argv[2];
for (const n of process.argv[3]?.split(',') ?? ['biuro', 'ulica', 'bar', 'schody', 'm14', 'lab', 'komisariat', 'willa', 'sadowa', 'cmentarz']) {
  const U = new Function(fs.readFileSync(`${R}/scenografia/${n}/uklad.js`, 'utf8') + `;return UKLAD_${n.toUpperCase()}`)();
  const N = JSON.parse(fs.readFileSync(`${R}/scenografia/${n}/siatka.json`, 'utf8')).nav, { z: Z, w } = N;
  const near = (x, y) => { let b = 1e9, i = -1; Z.forEach((z, k) => { if (z < 0) return; const d = Math.hypot((k % w) + N.x - x, ((k / w) | 0) + N.y - y); if (d < b) { b = d; i = k; } }); return [b, i]; };
  const q = [near(...U.start)[1]], S = new Set(q);
  while (q.length) { const c = q.pop(); for (const d of [1, -1, w, -w]) { const k = c + d; if (k >= 0 && k < Z.length && Math.abs((k % w) - (c % w)) <= 1 && Z[k] >= 0 && !S.has(k) && Math.abs(Z[k] - Z[c]) <= 4) { S.add(k); q.push(k); } } }
  const P = [['start', U.start], ...Object.entries(U.punkty).map(([k, v]) => [k, v.at]), ...Object.entries(U.postacie).map(([k, v]) => ['os ' + k, [v.x, v.y]])];
  console.log(n, 'pola', Z.filter((z) => z >= 0).length, 'osiągalne', S.size, P.map(([k, p]) => { const [d, i] = near(p[0], p[1]); return [k, d.toFixed(1), S.has(i)]; }).filter((a) => a[1] > 1.5 || !a[2]).map(String));
}
