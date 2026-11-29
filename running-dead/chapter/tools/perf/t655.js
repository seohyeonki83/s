const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify({ genes: 5, clr: { '1e': 1, '1n': 1, '1h': 1 }, sub: { '1e0': 1, '1e1': 1, '1n0': 1, '1n1': 1, '1h0': 1, '1h1': 1 }, up: { hp: 180, ahp: 180, atk: 180 }, tr: { start: 2, wpn: 1 }, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1 })); } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html'); await p.waitForFunction(() => window.__rd && window.__rd.me, null, { timeout: 60000 });
  console.log(await p.evaluate(() => window.__rd.ev(`JSON.stringify({ tr: CH_SV.tr, all: chTpAll(), left: chTpLeft(), c: [0,1,2,9].map(chTrCost), saved: JSON.parse(localStorage.getItem('rd_save_v1')).t655 })`)), errs.slice(0,2));
  await b.close(); })();
