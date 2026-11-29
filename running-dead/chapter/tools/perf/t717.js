const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
for (const d of ['e', 'n', 'h']) {
const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); p.on('pageerror', (e) => errs.push(d + ': ' + e.message + ' ' + (e.stack || '').split('\n')[1]));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/var/c617_' + d + '.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 60000 });
await p.evaluate(() => document.querySelectorAll('.okBtn').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
const r = await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; const L = []; chSf.on = true; let lastN = 0, lastB = 0;
  window.__noRender = true; let st = 0;
  for (let i = 0; i < 30 * 40 && st < 300; i++) { paused = false; me.hp = me.maxHp; if (!chSf.boss && i % 30 === 0) chSf.T = Math.max(chSf.T, chSfAt(chSf.n + 1) - 0.05); stepWorld(1 / 30); document.querySelectorAll('.sqx').forEach((e) => e.remove()); for (const w of teamWait) w.hold = false;
    if (chSf.n !== lastN) { lastN = chSf.n; L.push(Math.round(chSf.T) + '초 ' + chSf.n + '번째 ' + (chSf.boss ? '보스' : '특공대')); }
    if (chTanks.length !== lastB) { lastB = chTanks.length; L.push(Math.round(chSf.T) + '초 보스 등장 ' + chTanks.map((t) => t.gt ? '건트럭' : t.dozer ? '불도저' : '장갑차').join(',')); }
    if (chSf.bossOut) st++; }
  return L.join(' | ') + ' · 목표: ' + chObjText() + ' · 군인 웨이브 ' + (chSf.wn || 0); })()`));
console.log(d, r);
}
console.log('errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
