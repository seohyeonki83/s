const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  const shots = []; 
  await p.evaluate(() => window.__rd.ev(`(() => { const A = { x0: -1, z0: -1, x1: 1, z1: 1 }; chNoMix = true; window.__R = []; for (const [ox, oz, fight] of [[-1.6, -1.2, 0], [1.6, -1.2, 1]]) { const c = addCitizen(me.foot.x + ox, me.foot.z + oz, A, 'robot'); c.space = me.space; c.hp = c.maxHp = 1e9; c.speed = 0; window.__R.push(c); } me.hp = me.maxHp = 1e9; })()`));
  await p.evaluate(() => window.__rd.ev(`(() => { for (let i = 0; i < 10; i++) stepWorld(1 / 30); })()`)); for (let j = 0; j < 4; j++) { await p.waitForTimeout(400); await p.evaluate(() => { document.querySelectorAll('.okBtn').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))); }); } await p.waitForTimeout(1500); await p.evaluate(() => window.__rd.ev(`(() => { for (const el of document.querySelectorAll('#acq, .okBtn, #pick')) el.remove(); acqOpen = false; })()`));
  for (let k = 0; k < 3; k++) { const xy = (await p.evaluate(() => window.__rd.ev(`(() => { paused = true; for (let i = 0; i < 4; i++) stepWorld(1 / 30); for (const c of window.__R) { c.foot.x = me.foot.x + (c === window.__R[0] ? -1.6 : 1.6); c.foot.z = me.foot.z + 1.4; } place(); draw(0); renderer.render(scene, camera); const [ax, ay] = toStage(window.__R[0].mesh.position), [bx, by] = toStage(window.__R[1].mesh.position); return [ax, ay, bx, by]; })()`))); console.log(JSON.stringify(xy));
    const f = process.argv[3] + k + '.png'; await p.screenshot({ path: f, clip: { x: Math.max(0, xy[0] - 45), y: Math.max(0, Math.min(xy[1], xy[3]) - 45), width: Math.min(390 - Math.max(0, xy[0] - 45), xy[2] - xy[0] + 90), height: 90 + Math.abs(xy[3] - xy[1]) } }); shots.push(f); }
  console.log(shots.join(' ')); await b.close(); })();
