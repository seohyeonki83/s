const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const sg of [false, true]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  await p.evaluate((sg) => window.__rd.ev(`(() => { const A = { x0: -1, z0: -1, x1: 1, z1: 1 }; chNoMix = true; const c = addCitizen(me.foot.x - 3, me.foot.z, A, 'police'); if (${sg}) chMakeSg(c); c.met = true; c.space = me.space; me.hp = me.maxHp = 1e7; window.__h = []; let last = me.hp; (function tick() { if (me.hp < last) window.__h.push(+(last - me.hp).toFixed(2)); last = me.hp; requestAnimationFrame(tick); })(); })()`), sg);
  await p.waitForTimeout(6000);
  console.log(sg ? 'shotgun' : 'police', JSON.stringify(await p.evaluate(() => window.__h)));
  await ctx.close(); }
  await b.close(); })();
