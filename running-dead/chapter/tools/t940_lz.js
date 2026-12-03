// 저격 레이저: 공격 중 / 아닐 때 켜짐 여부 (게임 시간으로 진행)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const ev = (c) => p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message; } }, c);
  console.log(await ev(`(() => { const A = chRoamArea(me.foot.x, me.foot.z); const s = addCitizen(me.foot.x + 5, me.foot.z, A, 'sniper'); s.sleep = false; window.__s = s; me.hp = me.maxHp = 1e9; window.__shots = 0; const S0 = shoot; shoot = function (c, z) { if (c === s) window.__shots++; return S0(c, z); }; return 'ok'; })()`));
  const unp = async () => { for (let i = 0; i < 6; i++) { await p.waitForTimeout(300); await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go, .tutOk, [data-ok]').forEach((x) => { x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); x.click && x.click(); })); } };
  await unp(); console.log('paused?', await ev('paused'));
  const on = async () => (await ev(`chLz.some((l) => l.core.visible)`)) + ' paused=' + (await ev('paused')) + ' clock=' + (await ev('clock.toFixed(1)'));
  console.log(await ev('JSON.stringify({d: Math.hypot(__s.foot.x - me.foot.x, __s.foot.z - me.foot.z), sight: __s.sight, nz: !!nearestZombie(__s, __s.sight, true), sees: sees(__s, me), st: __s.state, sl: __s.sleep, mh: me.hp > 0, dead: me.dead, sp: [__s.space, me.space]})'));
  await unp(); await p.waitForTimeout(1500); console.log('가까이 (공격):', await on(), await ev('__shots'), await ev('__s.state'));
  await ev(`(() => { __s.foot.x = me.foot.x + 60; __s.lzZ = null; return 1; })()`); await unp(); await p.waitForTimeout(1500); console.log('멀리 (대상 없음):', await on(), await ev('__s.state'));
  await ev(`(() => { __s.foot.x = me.foot.x + 5; return 1; })()`); await unp(); await p.waitForTimeout(1500); console.log('다시 가까이:', await on(), await ev('JSON.stringify({st: __s.state, shots: __shots, d: Math.hypot(__s.foot.x - me.foot.x, __s.foot.z - me.foot.z), nz: !!nearestZombie(__s, __s.sight, true), hp: __s.hp, kind: __s.kind})'));
  await ev(`(() => { __s.foot.x = me.foot.x + 5; __s.foot.z = me.foot.z; __s.state = 'fight'; return 1; })()`); await p.waitForTimeout(300); console.log('붙여 놓고:', await on(), await ev('__shots')); await ev(`(() => { __s.stunT = 5; return 1; })()`); await unp(); await p.waitForTimeout(1000); console.log('감전 중:', await on()); console.log(await ev('JSON.stringify({clock, lzT: __s.lzT, n: bodies.filter((b) => b.sniper && b.kind === "citizen" && b.lzT !== undefined && clock - b.lzT < 0.4).length, paused: typeof paused !== "undefined" ? paused : null})'));
  console.log('errs', JSON.stringify(errs)); await b.close(); })();
