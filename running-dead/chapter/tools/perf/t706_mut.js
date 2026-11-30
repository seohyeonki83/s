const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  const r = await p.evaluate(() => new Promise((res) => { const R = window.__rd; R.ev(`(() => { const c = bodies.find((b) => b.kind === 'citizen' && Math.hypot(b.foot.x - me.foot.x, b.foot.z - me.foot.z) > 12); chMutFoc.push(c); pendingAward.push('mut:armor'); })()`);
    const t0 = performance.now(), log = []; let last = null, st = 0, tb = 0;
    const f = () => { const t = Math.round(performance.now() - t0), co = R.ev('camOff.x.toFixed(2) + "," + camOff.y.toFixed(2)'), btn = !!document.querySelector('#acq .okBtn');
      if (co !== last) { log.push(t + ':' + co); last = co; }
      if (st === 0 && btn) { log.push(t + ':BTN dim=' + R.ev('hiDim.visible')); st = 1; tb = t; window.__shotNow = 1; window.__btnAt = 1; setTimeout(() => { document.querySelector('#acq .okBtn').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); log.push(Math.round(performance.now() - t0) + ':OK'); st = 2; }, 1500); }
      if (st === 2 && !R.ev('acqOpen')) { log.push(t + ':back'); res(log.join(' | ')); return; }
      if (t > 8000) { res('timeout ' + log.slice(-8).join(' | ')); return; } requestAnimationFrame(f); }; requestAnimationFrame(f); }));
  console.log(r); await b.close(); })();
