const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  const shots = [];
  for (const [name, ex, T] of [['car', `const o = objs.find((q) => q.type === 'car' && q.car && !q.car.barr && !q.car.wall); me.foot.x = o.car.x + 2.5; me.foot.z = o.car.z + 1.5; me.space = null; breakObj(o);`, 1.2], ['pump', `const q = bodies.find((b) => b.prop === 'pump'); me.foot.x = q.foot.x + 2.5; me.foot.z = q.foot.z + 1.5; me.space = null; q.sleep = false; breakSafe(q);`, 2.5], ['spark', `const A = { x0: -1, z0: -1, x1: 1, z1: 1 }; const r = addCitizen(me.foot.x + 2, me.foot.z, A, 'robot'); chRobotDie(r); bodies.splice(bodies.indexOf(r), 1); scene.remove(r.mesh);`, 0.05]]) {
    await p.evaluate(([ex, T]) => window.__rd.ev(`(() => { paused = true; ${ex} let t = 0; while (t < ${T}) { stepWorld(1 / 30); t += 1 / 30; } chShA = 0; place(); draw(0); renderer.render(scene, camera); })()`), [ex, T]);
    const f = 'fx822_' + name + '.png'; await p.screenshot({ path: f, clip: { x: 45, y: 200, width: 300, height: 300 } }); shots.push(f); }
  console.log(shots.join(' ')); await b.close(); })();
