// node perf/dump.js <variant> @codefile out.png  — 코드가 돌려준 dataURL을 PNG로 저장
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const code = require('fs').readFileSync(process.argv[3].slice(1), 'utf8');
  const r = await p.evaluate((c) => { try { return window.__rd.ev(c); } catch (e) { return 'THROW ' + e.message; } }, code);
  if (typeof r === 'string' && r.startsWith('data:image/png;base64,')) { require('fs').writeFileSync(process.argv[4], Buffer.from(r.slice(22), 'base64')); console.log('saved', process.argv[4]); } else console.log(String(r).slice(0, 400));
  if (errs.length) console.log('ERR', errs.slice(0, 3)); await b.close(); })();
