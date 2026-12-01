const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  console.log(await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e7; chSf.bossOut = true; chBossSpawn(teamSeg(), 'gtruck'); const car = cars[cars.length - 1]; window.__gt = car; window.__log = [];
    const H = buildings.filter((B) => B.type === 'hill').sort((a, c) => Math.hypot((a.x0 + a.x1) / 2 - me.foot.x, (a.z0 + a.z1) / 2 - me.foot.z) - Math.hypot((c.x0 + c.x1) / 2 - me.foot.x, (c.z0 + c.z1) / 2 - me.foot.z))[0];
    const m = CAR_W * 1.2 + 0.2; car.x = H.x0 - 1.4; car.z = (H.z0 + H.z1) / 2 - 6; car.tkPX = car.x; car.tkPZ = car.z; car.x = (H.x0 + H.x1) / 2; car.z = H.z0 - 1.6; car.tkPX = car.x; car.tkPZ = car.z; me.foot.x = car.x + 4; me.foot.z = H.z0 + 14; return 'car ' + car.x.toFixed(1) + ',' + car.z.toFixed(1) + ' gt=' + !!car.gt + ' tank=' + !!car.tank + ' state=' + car.state + ' hill ' + [H.x0, H.z0, H.x1, H.z1].map((v) => v.toFixed(1)).join(','); })()`)));
  for (let i = 0; i < 25; i++) { await p.waitForTimeout(400); await p.evaluate(() => window.__rd.ev(`window.__log.push([window.__gt.x.toFixed(1), window.__gt.z.toFixed(1), window.__gt.gtPh, (window.__gt.gtHillS || 0).toFixed(1), (clock - (window.__gt.gtHillAt || -9)).toFixed(2)].join(' '))`)); }
  console.log((await p.evaluate(() => window.__log)).join(' | ')); await b.close(); })();
