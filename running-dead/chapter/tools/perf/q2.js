// 질의 (준비 스크립트 포함): node perf/q2.js <variant> <codefile> [initfile]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; }); if (process.env.NA) await ctx.addInitScript((n) => { window.__NA = n; }, +process.env.NA);
  if (process.argv[4]) { const txt = fs.readFileSync(process.argv[4], 'utf8'); await ctx.addInitScript((t) => { window.__slot619 = t; }, txt); }
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 3).join(' | ')));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const code = fs.readFileSync(process.argv[3], 'utf8');
  console.log(await p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message + ' ' + (e.stack || '').split('\n').slice(0, 4).join(' | '); } }, code));
  if (errs.length) console.log('ERR', errs.slice(0, 3)); await b.close(); })();
