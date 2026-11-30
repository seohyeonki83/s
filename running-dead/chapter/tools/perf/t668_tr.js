// c668 검증: 특성 30칸 — (1) 판 안: 리셋 · 비용 · 효과  (2) 아웃게임: 특성 창 게이지 · 강화 눌러 보기
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1, '1n': 1, '1h': 1 }, sub: { '1e0': 1, '1e1': 1, '1n0': 1, '1n1': 1, '1h0': 1, '1h1': 1 }, up: { hp: 180, ahp: 180, atk: 180 }, tr: { start: 3, wpn: 2 }, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1 };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const mk = async (scale) => { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: scale }); await ctx.addInitScript((sv) => { window.__seed = 145421; if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' })); return [ctx, p, errs]; };
  { const [ctx, p, errs] = await mk(1);   // (1) 판 안
    await p.goto('file://' + __dirname + '/../var/c668_e.html'); await p.waitForFunction(() => window.__rd && window.__rd.me, null, { timeout: 90000 });
    console.log('판 안:', await p.evaluate(() => window.__rd.ev(`(() => { const o = { tr0: JSON.stringify(CH_SV.tr), all: chTpAll(), left: chTpLeft(), flag: JSON.parse(localStorage.getItem('rd_save_v1')).t668, max: CH_TR_MAX, cost: [0, 1, 2, 29].map(chTrCost), sum1: Array.from({ length: 30 }, (_, i) => chTrCost(i)).reduce((a, c) => a + c, 0) };
      const T = (tr) => { CH_SV.tr = tr; return { wpn: chWpnMax(), str: +chStrB().toFixed(2), left: chTpLeft(), fx: CH_TRD.map((d) => d.fx(chTrait(d.k))) }; };
      o.wpn = [0, 2, 3, 6, 17, 18, 20, 21, 23, 24, 27, 29, 30].map((L) => L + ':' + T({ wpn: L }).wpn).join(' ');
      o.start = [0, 2, 3, 5, 6, 9, 30].map((L) => L + ':' + T({ start: L }).fx[0]).join(' | ');
      o.str = [1, 3, 30].map((L) => L + ':' + T({ str: L }).str).join(' '); o.amp = [1, 3, 30].map((L) => L + ':' + T({ amp: L }).fx[2]).join(' | ');
      o.allMaxLeft = T({ start: 30, str: 30, amp: 30, wpn: 30 }).left - o.all;
      CH_SV.tr = { amp: 30 }; chAmpAcc = 0; let g0 = CH_SV.genes; for (let i = 0; i < 300; i++) chGeneAmp(); o.amp300 = CH_SV.genes - g0;
      CH_SV.tr = { start: 6 }; const n0 = zombies.length; chStartAllies(); o.startAt6 = bodies.filter((c) => c.kind === 'ally').length; CH_SV.tr = {}; return JSON.stringify(o); })()`)), errs.slice(0, 2)); await ctx.close(); }
  { const [ctx, p, errs] = await mk(2);   // (2) 아웃게임
    await p.goto('file:///home/user/s/running-dead/chapter/c668.html'); await p.waitForSelector('[data-trs]', { timeout: 90000 }); await p.waitForTimeout(800);
    await p.evaluate(() => document.querySelector('[data-trs]').click()); await p.waitForTimeout(500);
    const read = () => p.evaluate(() => { const d = document.querySelector('.trd'); return d ? { lv: d.querySelector('.lv').textContent, g: d.querySelector('.tgw b').textContent, btn: (d.querySelector('.up') || d.querySelector('.mxb')).textContent.trim(), now: d.querySelectorAll('.de div')[0].textContent, next: (d.querySelectorAll('.de div')[1] || {}).textContent, tp: document.querySelector('.tpn').textContent, rows: [...document.querySelectorAll('.trt .lv')].map((x) => x.textContent).join(',') } : null; });
    console.log('열자마자:', JSON.stringify(await read()));
    const up = async (n) => { for (let i = 0; i < n; i++) { await p.evaluate(() => { const u = document.querySelector('.trd .up'); if (u && !u.disabled) u.click(); }); await p.waitForTimeout(120); } };
    await up(1); console.log('시작 동료 1번:', JSON.stringify(await read())); await p.screenshot({ path: __dirname + '/../shots/c668_tr1.png' });
    await up(2); console.log('시작 동료 3번:', JSON.stringify(await read()));
    await p.evaluate(() => document.querySelector('.trt[data-sel="wpn"]').click()); await p.waitForTimeout(300); await up(4); console.log('무기 해금 4번:', JSON.stringify(await read())); await p.screenshot({ path: __dirname + '/../shots/c668_tr2.png' });
    await up(20); console.log('포인트 다 쓸 때까지:', JSON.stringify(await read()));
    await p.evaluate(() => document.querySelector('.trt[data-sel="amp"]').click()); await p.waitForTimeout(300); console.log('유전자 증폭 탭:', JSON.stringify(await read()));
    console.log('저장:', await p.evaluate(() => JSON.stringify(JSON.parse(localStorage.getItem('rd_save_v1')).tr)), 'errors', JSON.stringify(errs.slice(0, 3))); await ctx.close(); }
  await b.close(); })();
