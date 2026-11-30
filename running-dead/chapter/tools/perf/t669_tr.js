// c669 검증: 특성 창 30칸 게이지(3칸 묶음 10개) + 3칸이 찰 때 단계 +1 연출
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1, '1n': 1, '1h': 1 }, sub: { '1e0': 1, '1e1': 1, '1n0': 1, '1n1': 1, '1h0': 1, '1h1': 1 }, up: { hp: 180, ahp: 180, atk: 180 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const W of [390, 320]) { const ctx = await b.newContext({ viewport: { width: W, height: 844 }, deviceScaleFactor: 2 }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
    await p.goto('file:///home/user/s/running-dead/chapter/c669.html'); await p.waitForSelector('[data-trs]', { timeout: 90000 }); await p.waitForTimeout(800);
    await p.evaluate(() => document.querySelector('[data-trs]').click()); await p.waitForTimeout(500);
    const read = () => p.evaluate(() => { const d = document.querySelector('.trd'), g = d.querySelector('.tg30'), r = g.getBoundingClientRect(), sh = document.querySelector('.sh').getBoundingClientRect(); return { lv: d.querySelector('.lv').childNodes[0].textContent, n: g.dataset.n, groups: g.querySelectorAll('.tgg').length, cells: g.querySelectorAll('i').length, done: g.querySelectorAll('.tgg.dn').length, cap: d.querySelector('.tgw').textContent, plus1: !!d.querySelector('.trp1'), anims: document.getAnimations().length, fits: r.left >= sh.left - 0.5 && r.right <= sh.right + 0.5, gw: Math.round(r.width), rows: [...document.querySelectorAll('.trt')].map((x) => x.querySelector('.tg30').dataset.n + ':' + x.querySelector('.lv').textContent).join(' ') }; });
    console.log(W, '열자마자', JSON.stringify(await read()));
    const up = () => p.evaluate(() => { const u = document.querySelector('.trd .up'); if (u && !u.disabled) u.click(); });
    await up(); await p.waitForTimeout(60); console.log(W, '1번', JSON.stringify(await read())); await p.waitForTimeout(400);
    await up(); await p.waitForTimeout(400);
    await up(); await p.waitForTimeout(230); const mid = await read(); await p.screenshot({ path: __dirname + `/../shots/c669_step_${W}.png` }); console.log(W, '3번 (연출 중)', JSON.stringify(mid));
    await p.waitForTimeout(1500); console.log(W, '3번 (끝난 뒤)', JSON.stringify(await read()));
    await up(); await p.waitForTimeout(600); await p.screenshot({ path: __dirname + `/../shots/c669_after_${W}.png` }); console.log(W, '4번', JSON.stringify(await read()), 'errors', JSON.stringify(errs.slice(0, 3)));
    await ctx.close(); }
  await b.close(); })();
