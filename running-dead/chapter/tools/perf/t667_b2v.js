// c667 화면 확인: node perf/t667v.js <base> <seed> <name> — 도시 구역을 따라 올라가며 화면을 찍어 한 장으로 붙인다
const { chromium } = require('playwright'); const fs = require('fs');
const base = process.argv[2], seed = +process.argv[3] || 1, name = process.argv[4] || 'v';
const f = `${base}_t2_${seed}`; if (!fs.existsSync(__dirname + '/../var/' + f + '.html')) { const src = fs.readFileSync(__dirname + '/../var/' + base + '.html', 'utf8').replace('window.__map = "b";', `window.__map = "m"; window.__stg = 2; window.__dif = "e"; window.__seed = ${seed};`).replace('window.__rd = { get me() { return me; },', 'window.__rd = { ev: (s) => eval(s), get me() { return me; },'); fs.writeFileSync(__dirname + '/../var/' + f + '.html', src); }
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/../var/' + f + '.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 90000 });
const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
const pts = await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; const Z = CH_MAP.zones.slice(1); const x0 = Z[0][0], x1 = Z[0][2], zt = Math.min(...Z.map((q) => q[1])), zb = Math.max(...Z.map((q) => q[3])); const out = []; for (let z = zb - 14; z > zt; z -= 22) for (const x of [x0 + 10, x1 - 10]) out.push([x, z]); return JSON.stringify(out); })()`));
const P = JSON.parse(pts); const shots = [];
for (let i = 0; i < P.length; i++) { const [x, z] = P[i];
  await p.evaluate(([x, z]) => window.__rd.ev(`(() => { for (const c of bodies) if (c.kind === 'citizen') { c.sleepHold = 1; } me.foot.set(${x}, 0, ${z}); me.space = spaceOf(${x}, ${z}); me.vel.set(0, 0); areaOff.set(0, 0); camOff.set(0, 0); for (let i = 0; i < explored.length; i++) explored[i] = 1; mmDirty = true; paused = false; for (let f = 0; f < 3; f++) { me.hp = me.maxHp; stepWorld(1 / 60); } paused = true; renderer.render(scene, camera); })()`), [x, z]);
  await p.waitForTimeout(250); const fn = __dirname + `/../shots/${name}_${i}.png`; await p.screenshot({ path: fn }); shots.push(fn); }
console.log(JSON.stringify({ pts: P.length, errs: errs.slice(0, 3) })); await b.close();
fs.writeFileSync(__dirname + `/../shots/${name}_list.txt`, shots.join('\n')); })();
