// c667 주행: node perf/t667w.js <base> <seed> — 스테이지 2에서 북쪽으로 걸어 올라가며 (무적) 오류 · 진행을 본다
const { chromium } = require('playwright'); const fs = require('fs');
const base = process.argv[2], seed = +process.argv[3] || 1;
const f = `${base}_t2_${seed}`; if (!fs.existsSync(__dirname + '/../var/' + f + '.html')) { const src = fs.readFileSync(__dirname + '/../var/' + base + '.html', 'utf8').replace('window.__map = "b";', `window.__map = "m"; window.__stg = 2; window.__dif = "e"; window.__seed = ${seed};`).replace('window.__rd = { get me() { return me; },', 'window.__rd = { ev: (s) => eval(s), get me() { return me; },'); fs.writeFileSync(__dirname + '/../var/' + f + '.html', src); }
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(1, 3).join(' | ')));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/../var/' + f + '.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 90000 });
const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(600);
const r = await p.evaluate(() => window.__rd.ev(`(() => { window.__noRender = true; me.hp = me.maxHp = 1e9; const z0 = me.foot.z, tr = []; let stuck = 0, lastZ = z0, maxAl = 0, dir = 1;
  for (let f = 0; f < 60 * 75; f++) { paused = false; me.hp = me.maxHp; pid = 1; if (f % 240 === 0) { if (lastZ - me.foot.z < 1.5) { stuck++; dir = -dir; } lastZ = me.foot.z; } move.set(f % 240 < 60 && stuck ? dir : 0, -1);
    stepWorld(1 / 60); document.querySelectorAll('#pick, .sqx, #misx, #tut, #acq').forEach((e) => e.remove()); lvOpen = false; acqOpen = false; tutOpen = false; tutQueue.length = 0; chMisQ.length = 0; paused = false; camAnim = null;
    maxAl = Math.max(maxAl, zombies.length - 1);
    if (f % 600 === 0) tr.push(Math.round(f / 60) + 's z' + me.foot.z.toFixed(0) + ' zone' + chZoneOf(me.foot.x, me.foot.z) + ' al' + (zombies.length - 1)); }
  return JSON.stringify({ z0: +z0.toFixed(1), z1: +me.foot.z.toFixed(1), north: +Math.min(...CH_MAP.zones.map((q) => q[1])).toFixed(1), stuck, maxAl, chk: !!(chB && chB.chkCap), entered: !!(chB && chB.entered), tr }); })()`));
console.log('seed', seed, r, 'errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
