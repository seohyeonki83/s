const { chromium } = require('playwright');
const SAVE = { genes: 345, clr: { '1e': 1 }, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader'] }); const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + process.argv[2] + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(500);
  const h = () => p.evaluate(() => { const g = document.querySelector('.gof .go'); return g.textContent.trim().slice(0, 12) + ':' + Math.round(g.getBoundingClientRect().height); });
  const out = []; for (const c of ['1e', '1n', '1h', '2e', '2n', 't']) { await p.click('.cb[data-cb="' + c + '"]'); await p.waitForTimeout(150); out.push(c + ' ' + await h()); } console.log(out.join(' | ')); await b.close(); })();
