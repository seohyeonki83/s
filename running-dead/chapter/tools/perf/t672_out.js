// c672 검증: 옛 저장(강화제 칸 없음)으로 아웃게임을 열어도 문제없고, 저장에 강화제 5칸이 0으로 생기는지
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1 }, sub: {}, up: { hp: 10, ahp: 10, atk: 10 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + (process.argv[2] || 'c672') + '.html'); await p.waitForSelector('[data-trs]', { timeout: 90000 }); await p.waitForTimeout(800);
  await p.screenshot({ path: __dirname + '/t672_out.png' });
  console.log(JSON.stringify(await p.evaluate(() => { const o = JSON.parse(localStorage.getItem('rd_save_v1')); return { enh: o.enh, genes: o.genes, btns: [...document.querySelectorAll('button')].map((x) => x.textContent.trim().slice(0, 12)).filter(Boolean).slice(0, 12) }; })), 'errors', JSON.stringify(errs.slice(0, 3)));
  await b.close(); })();
