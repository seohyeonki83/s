// c670 검증: 찍어 둔 특성이 한 번 초기화되고 포인트가 전부 돌아오는지 · 다시 찍은 건 다음에 열어도 남는지
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1, '1n': 1, '1h': 1 }, sub: { '1e0': 1, '1e1': 1, '1n0': 1, '1n1': 1, '1h0': 1, '1h1': 1 }, up: { hp: 180, ahp: 180, atk: 180 }, tr: { start: 3, wpn: 4 }, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  const open = async () => { await p.goto('file:///home/user/s/running-dead/chapter/c670.html'); await p.waitForSelector('[data-trs]', { timeout: 90000 }); await p.waitForTimeout(600); await p.evaluate(() => document.querySelector('[data-trs]').click()); await p.waitForTimeout(400);
    return p.evaluate(() => ({ tp: document.querySelector('.tpn').textContent, rows: [...document.querySelectorAll('.trt')].map((x) => x.querySelector('.tg30').dataset.n + ':' + x.querySelector('.lv').textContent).join(' '), save: (() => { const o = JSON.parse(localStorage.getItem('rd_save_v1')); return { tr: o.tr, t670: o.t670, genes: o.genes, up: o.up, clr: Object.keys(o.clr).length, sub: Object.keys(o.sub).length }; })() })); };
  console.log('전 저장: 시작 동료 3칸 · 무기 해금 4칸 (쓴 포인트 33 + 46 = 79, 남은 2)');
  console.log('처음 열기:', JSON.stringify(await open()));
  await p.evaluate(() => { const u = document.querySelector('.trd .up'); if (u && !u.disabled) u.click(); }); await p.waitForTimeout(300);
  console.log('한 칸 찍고 다시 열기:', JSON.stringify(await open()), 'errors', JSON.stringify(errs.slice(0, 3)));
  await b.close(); })();
