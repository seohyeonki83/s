// node perf/shot.js <variant> @codefile out.png [waitMs] [dsf]  — 코드를 돌리고 잠깐 기다린 뒤 화면을 찍는다
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: +(process.argv[6] || 1) }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 3).join(' | ')));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  const code = require('fs').readFileSync(process.argv[3].slice(1), 'utf8');
  console.log(await p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message + ' ' + (e.stack || '').split('\n').slice(0, 4).join(' | '); } }, code));
  await p.waitForTimeout(+(process.argv[5] || 600)); await p.screenshot({ path: process.argv[4] });
  if (errs.length) console.log('ERR', errs.slice(0, 3)); await b.close(); })();
