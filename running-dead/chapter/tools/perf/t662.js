const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const st of [1, 2, 3]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/c662_s' + st + '.html'); await p.waitForFunction(() => window.__rd && window.__rd.me, null, { timeout: 120000 });
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(1500);
  await p.evaluate(() => window.__rd.ev(`(() => { chChestN = 3; })()`));
  await p.waitForTimeout(800);
  const txt = await p.evaluate(() => document.getElementById('chmis') && document.getElementById('chmis').innerText.replace(/\n/g, ' | '));
  await p.screenshot({ path: __dirname + '/../shots/c662_s' + st + '_hud.png', clip: { x: 0, y: 0, width: 390, height: 160 } });
  await press('#chmis .mg'); await p.waitForTimeout(500);
  const pop = await p.evaluate(() => { const o = document.getElementById('acq'); return o ? o.innerText.replace(/\n/g, ' | ') : null; });
  await p.screenshot({ path: __dirname + '/../shots/c662_s' + st + '_pop.png' });
  await press('#acq .okBtn'); await p.waitForTimeout(300);
  const closed = await p.evaluate(() => !document.getElementById('acq') && !window.__rd.ev('paused'));
  console.log(st, 'HUD:', txt, '|| POP:', pop, '|| closed:', closed, errs.slice(0, 2));
  await ctx.close(); }
  await b.close(); })();
