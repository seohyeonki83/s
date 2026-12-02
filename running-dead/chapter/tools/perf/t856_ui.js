const { chromium } = require('playwright');
const SAVE = { genes: 50, clr: { '1e': 1 }, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, v6: 1, gem: 30, wp: { taser: [12, 2, 1, 0, 0], cash: [3, 0, 0, 0, 0], bomb: [0, 10, 0, 0, 0], mutate: [0, 0, 0, 1, 0], awaken: [0, 0, 0, 0, 1] }, enh: { taser: 40, cash: 5, bomb: 0, mutate: 0, awaken: 0 } };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + process.argv[2] + '.html'); await p.waitForSelector('[data-eqs]', { timeout: 90000 }); await p.waitForTimeout(600);
  const out = process.argv[3];
  await p.click('[data-ehs]'); await p.waitForTimeout(400); await p.click('[data-ehw="bomb"]'); await p.waitForTimeout(300); await p.screenshot({ path: out + '_a.png' });
  for (const i of [1, 2, 3]) { await p.click('[data-zm="' + i + '"]'); await p.waitForTimeout(300); await p.screenshot({ path: out + '_z' + i + '.png' }); await p.mouse.click(195, 420); await p.waitForTimeout(200); }
  console.log('errs', JSON.stringify(errs)); await b.close(); })();
