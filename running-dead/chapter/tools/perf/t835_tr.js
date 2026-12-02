const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const SAVE = { genes: 5, clr: {}, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, enh: {} };
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage();
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + process.argv[2] + '.html'); await p.waitForSelector('[data-trs]', { timeout: 90000 }); await p.waitForTimeout(500);
  await p.click('[data-trs]'); await p.waitForTimeout(300); await p.click('[data-sel="luck"]'); await p.waitForTimeout(200);
  for (let i = 0; i < 4; i++) { await p.click('.up[data-tr="luck"]'); await p.waitForTimeout(150); }
  await p.waitForTimeout(800); const tr = await p.evaluate(() => JSON.parse(localStorage.getItem('rd_save_v1')).tr); console.log(JSON.stringify(tr));
  await p.screenshot({ path: process.argv[3] }); await b.close(); })();
