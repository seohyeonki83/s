// c678 검증: 클리어 연출 (체크 도장 → 다음 스테이지 해금) 이 새 배치에서 도는지 — 끝나면 다음에 할 곳이 골라져 있는지
const { chromium } = require('playwright');
const SAVE = { genes: 345, clr: { '1e': 1 }, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, last: '1e' };
const V = process.argv[2] || 'c678';
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); window.name = 'rd-anim:1:e'; } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + V + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 });
  const st = () => p.evaluate(() => ({ blk: !!document.querySelector('#outg .blk'), sel: [...document.querySelectorAll('.cb.sel')].map((x) => x.dataset.cb).join(','), on: [...document.querySelectorAll('.cb.on')].map((x) => x.dataset.cb).join(','), lk: [...document.querySelectorAll('.nd.lk')].map((x) => x.dataset.st).join(','), pn: ((document.querySelector('#outg .pn .t1') || {}).textContent || ''), scroll: Math.round(document.querySelector('#outg .map').scrollLeft) }));
  await p.waitForTimeout(300); console.log('연출 전:', JSON.stringify(await st())); await p.screenshot({ path: __dirname + '/t678_an0.png' });
  await p.waitForTimeout(900); await p.screenshot({ path: __dirname + '/t678_an1.png' });
  await p.waitForTimeout(3600); console.log('해금 중:', JSON.stringify(await st())); await p.screenshot({ path: __dirname + '/t678_an2.png' });
  await p.waitForTimeout(4200); console.log('연출 뒤:', JSON.stringify(await st())); await p.screenshot({ path: __dirname + '/t678_an3.png' });
  console.log('errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
