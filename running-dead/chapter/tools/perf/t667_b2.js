// c667 검증: node perf/t667.js <variant html (var/ 안)> <stage> <seed> [shot]  — 맵 폭 · 건물 겹침 · 랜드마크 뽑기 · 시작 자리 · 걸음 오류
const { chromium } = require('playwright'); const fs = require('fs');
const base = process.argv[2], stg = +process.argv[3] || 2, seed = +process.argv[4] || 1, shot = process.argv[5];
const src = fs.readFileSync(__dirname + '/../var/' + base + '.html', 'utf8').replace('window.__map = "b";', `window.__map = "m"; window.__stg = ${stg}; window.__dif = "e"; window.__seed = ${seed};`).replace('window.__rd = { get me() { return me; },', 'window.__rd = { ev: (s) => eval(s), get me() { return me; },');
const f = `${base}_t${stg}_${seed}`; fs.writeFileSync(__dirname + '/../var/' + f + '.html', src);
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(1, 3).join(' | ')));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/../var/' + f + '.html');
try { await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 90000 }); } catch (e) { console.log('not ready', errs); await b.close(); return; }
const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
const r = await p.evaluate(() => window.__rd.ev(`(() => {
  const tops = buildings.filter((B) => !B.parent && B.type !== 'hill');
  const types = {}; for (const B of tops) types[B.type] = (types[B.type] || 0) + 1;
  const gap = (a, q) => Math.max(q[0] - a.x1, a.x0 - q[2], q[1] - a.z1, a.z0 - q[3]);
  let minBB = 99, minBR = 99, minBA = 99, pair = '';
  for (let i = 0; i < tops.length; i++) for (let j = i + 1; j < tops.length; j++) { const A = tops[i], Q = tops[j]; if (A.gas || Q.gas) continue; const g = gap(A, [Q.x0, Q.z0, Q.x1, Q.z1]); if (g < minBB) { minBB = g; pair = A.type + '-' + Q.type; } }
  let brT = ''; for (const B of tops) { for (const q of CH_MAP.roads) { const g = gap(B, q); if (g < minBR) { minBR = g; brT = B.type; } } if (!B.gas) for (const A of CH_MAP.areas) minBA = Math.min(minBA, gap(B, A.r)); }
  let propIn = 0; for (const [t, x, z] of CH_MAP.props) { const r = (CH_MAP.pr || {})[t] || 0.4; for (const B of tops) if (x > B.x0 - r * 0.5 && x < B.x1 + r * 0.5 && z > B.z0 - r * 0.5 && z < B.z1 + r * 0.5) propIn++; }
  const rooms = buildings.filter((B) => B.parent).map((B) => B.type + '<' + B.parent.type);
  const city = CH_MAP.zones.slice(1).map((q) => [+(q[2] - q[0]).toFixed(1), +(q[3] - q[1]).toFixed(1)]);
  return JSON.stringify({ typeB: CH_TYPEB, lm: CH_MAP.lm || null, cityWH: city, baseWH: [CH_MAP.zones[0][2] - CH_MAP.zones[0][0], CH_MAP.zones[0][3] - CH_MAP.zones[0][1]], mmW: +(CH_MAP.mm.x1 - CH_MAP.mm.x0).toFixed(1), mmH: +(CH_MAP.mm.z1 - CH_MAP.mm.z0).toFixed(1), types, minBB: +minBB.toFixed(2), pair, minBR: +minBR.toFixed(2), brT, minBA: +minBA.toFixed(2), propIn, rooms, props: CH_MAP.props.length, lots: CH_MAP.lots.length, areas: CH_MAP.areas.map((a) => a.k).join(','), spots: CH_MAP.spots.length, popK: +CH_POPK.toFixed(3), start: [+me.foot.x.toFixed(1), +me.foot.z.toFixed(1)], south: +Math.max(...CH_MAP.zones.map((q) => q[3])).toFixed(1), safes: buildings.filter((B) => B.safe).length, people: bodies.filter((c) => c.kind === 'citizen').length + (typeof chDormB !== 'undefined' ? chDormB.filter((c) => c.kind === 'citizen').length : 0), cars: cars.length, SK: CH_SK });
})()`));
console.log('seed', seed, r);
const run = await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; let n = 0; for (let f = 0; f < 600; f++) { paused = false; me.hp = me.maxHp; stepWorld(1 / 60); n++; document.querySelectorAll('#pick, .sqx, #misx').forEach((e) => e.remove()); lvOpen = false; chMisQ.length = 0; } paused = true; return JSON.stringify({ frames: n, people: bodies.filter((c) => c.kind === 'citizen' && !c.dead).length + (typeof chDormB !== 'undefined' ? chDormB.filter((c) => c.kind === 'citizen').length : 0), awake: bodies.filter((c) => c.kind === 'citizen' && !c.sleep).length, cars: cars.length, moving: cars.filter((c) => c.tr).length }); })()`));
console.log('  run', run);
if (shot) { await p.evaluate(() => window.__rd.ev(`for (let i = 0; i < explored.length; i++) explored[i] = 1; mmDirty = true; paused = false;`)); await p.waitForTimeout(400);
  await p.screenshot({ path: __dirname + '/../shots/' + shot + '_view.png' });
  await p.evaluate(() => document.getElementById('minimap').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))); await p.waitForTimeout(900);
  await p.screenshot({ path: __dirname + '/../shots/' + shot + '_map.png' }); }
console.log('  errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
