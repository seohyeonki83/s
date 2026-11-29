// 간단 질의: node perf/q.js <variant> "<js expr in game scope>"
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 3).join(' | ')));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const code = process.argv[3].startsWith('@') ? require('fs').readFileSync(process.argv[3].slice(1), 'utf8') : process.argv[3];
  console.log(await p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message + ' ' + (e.stack || '').split('\n').slice(0, 4).join(' | '); } }, code));
  if (errs.length) console.log('ERR', errs.slice(0, 3)); await b.close(); })();
