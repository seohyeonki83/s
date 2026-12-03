const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const ev = (c) => p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message; } }, c);
  await ev(`(() => { me.hp = me.maxHp = 1e9; chSf.won = true; window.__t0 = clock; return 1; })()`);
  const out = []; for (const ms of [1000, 2500, 3500, 4500, 6000]) { await p.waitForTimeout(ms - (out.length ? [1000, 2500, 3500, 4500, 6000][out.length - 1] : 0)); out.push(await ev(`JSON.stringify({ 경과: +(clock - window.__t0).toFixed(1), 결과창: !!chRunOver })`)); }
  console.log(out.join(' | '), errs.slice(0, 2)); await b.close(); })();
