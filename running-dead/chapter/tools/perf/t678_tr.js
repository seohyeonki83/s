// c678 검증: 전체 화면(특성)에서 찍기 — 찍은 뒤에도 특성 화면이 그대로 떠 있고 탭 숫자 · 저장이 맞는지
const { chromium } = require('playwright');
const SAVE = { genes: 345, clr: { '1e': 1, '1n': 1, '1h': 1 }, sub: { '1e0': 1, '1e1': 1 }, up: { hp: 30, ahp: 30, atk: 30 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + (process.argv[2] || 'c678') + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(600);
  const st = () => p.evaluate(() => ({ full: !!document.querySelector('#outg .bd.full'), tabs: [...document.querySelectorAll('.bt .ugb')].map((x) => x.textContent.trim() + (x.classList.contains('on') ? '*' : '')).join('|'), tpn: (document.querySelector('.tpn') || {}).textContent || null, lv: (document.querySelector('.tt.on .hd2 b') || {}).textContent || null, tr: JSON.parse(localStorage.getItem('rd_save_v1')).tr }));
  await p.click('[data-trs]'); await p.waitForTimeout(250); console.log('특성 열기:', JSON.stringify(await st()));
  for (let i = 0; i < 2; i++) { await p.click('.tr2 .up'); await p.waitForTimeout(200); } await p.waitForTimeout(900); console.log('2번 찍기:', JSON.stringify(await st()));
  await p.click('[data-sel="str"]'); await p.waitForTimeout(300); console.log('괴력 탭:', JSON.stringify(await st())); await p.click('[data-lv]'); await p.waitForTimeout(300); await p.screenshot({ path: __dirname + '/t692_lv.png' }); console.log('돋보기:', await p.evaluate(() => (document.querySelector('.lvp .lst') || {}).textContent)); await p.click('[data-lvx]'); await p.waitForTimeout(200); await p.click('[data-sel="wpn"]'); await p.waitForTimeout(300); await p.screenshot({ path: __dirname + '/t692_wpn.png' });
  await p.click('[data-trs]'); await p.waitForTimeout(200); console.log('탭 다시(닫기):', JSON.stringify(await st()));
  console.log('errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
