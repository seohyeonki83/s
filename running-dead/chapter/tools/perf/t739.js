// 적 소개 연출에 걸리는 시간 재기: node t728.js <variant>
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }); await ctx.addInitScript(() => { window.__seed = 145421; });
const p = await ctx.newPage(); p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n')[1]));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/var/' + process.argv[2] + '.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 60000 });
const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1000); await press('.okBtn'); await p.waitForTimeout(600);
// 둘레 사람을 치우고 경찰을 9칸 옆에 놓는다 → 진짜 순서(줄 세우기)로 소개가 뜬다
await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; for (const c of bodies.slice()) if (c.kind === 'citizen' && Math.hypot(c.foot.x - me.foot.x, c.foot.z - me.foot.z) < 30) { c.foot.x += 300; c.sleep = true; c.met = false; }
  let x = me.foot.x + 5, z = me.foot.z; for (let k = 0; k < 40 && (spaceOf(x, z) || !freeSpot(x, z, null)); k++) { const a = k * 0.6; x = me.foot.x + Math.cos(a) * 5; z = me.foot.z + Math.sin(a) * 5; }
  chNoMix = true; const c = addCitizen(x, z, square(x, z), 'police'); chNoMix = false; c.sleep = false; c.met = true; c.fixed = true; c.atkT = 1e9; c.hp = c.maxHp = 1e9;
  delete CH_SV.seen.police; tutSeen.police = false; window.__tl = {}; const t0 = performance.now();
  window.__fl = []; let pf = 0; const tick = () => { const n = performance.now() - t0, T = window.__tl; const st = (paused?'P':'-')+(camAnim?'C':'-')+(hiAnim?'H':'-')+(tutOpen?'T':'-')+(document.getElementById('tut')?'O':'-')+(tutQueue.length)+(fxGapUntil>performance.now()?'g':'-'); const L = window.__fl[window.__fl.length-1]; if (!L || L[1] !== st) window.__fl.push([Math.round(n), st, Math.round(n-pf)]); pf = n; if (T.start === undefined && camAnim) T.start = n; if (T.st0 === undefined && tutOpen) T.st0 = n; if (T.start !== undefined && T.ov === undefined && document.getElementById('tut')) T.ov = n; if (T.ov !== undefined && T.dim === undefined && !hiAnim) T.dim = n; if (T.close !== undefined && T.back === undefined && !tutOpen) T.back = n; if (T.back === undefined) requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  window.__t0 = t0; return 1; })()`));
await p.waitForFunction(() => !!document.querySelector('#tut .close'), null, { timeout: 15000 }); await p.waitForTimeout(700);
const nmAnim = await p.evaluate(() => { const n = document.querySelector('#tut .nm'); return n ? getComputedStyle(n).animationDuration : null; });
const uiTr = await p.evaluate(() => { const e = document.querySelector('#stage.hiDim > :not(#view):not(#tut)'); return e ? getComputedStyle(e).transitionDuration : null; });
await p.screenshot({ path: __dirname + '/shots/' + process.argv[2] + '_tut.png' });
await p.evaluate(() => { window.__tl.close = performance.now() - window.__t0; document.querySelector('#tut .close').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); });
await p.waitForTimeout(2000);
const tl = await p.evaluate(() => window.__tl);
console.log(JSON.stringify(await p.evaluate(() => window.__fl)));
console.log('발견→카메라 출발', Math.round(tl.start), 'ms · 겹친 연출 대기', JSON.stringify({ paused0: tl.p0 }));
console.log(process.argv[2], '· 카메라 가는 시간', Math.round(tl.ov - tl.start), 'ms · 어두워지는 시간', Math.round(tl.dim - tl.ov), 'ms · 이름 튀어나오는 시간', nmAnim, '· 화면 UI 어두워지는 시간', uiTr, '· 닫기 뒤 돌아오는 시간', Math.round(tl.back - tl.close), 'ms', errs.length ? 'ERR ' + errs.slice(0, 2) : '');
await b.close(); })();
