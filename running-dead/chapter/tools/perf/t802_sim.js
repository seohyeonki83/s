// 경찰 1명 vs 무적 좀비 N명 — 게임 시간 10초 동안 경찰이 입힌 피해 합
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const out = [];
  for (const [sg, N] of JSON.parse(process.argv[3] || "[[false,1],[false,10],[true,1],[true,10]]")) for (let rep = 0; rep < 4; rep++) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  const r0 = await p.evaluate(([sg, N]) => window.__rd.ev(`(() => { const A = { x0: -1, z0: -1, x1: 1, z1: 1 }; chNoMix = true;
    const px = me.foot.x - 9, pz = me.foot.z; const c = addCitizen(px, pz, A, 'police'); if (${sg}) chMakeSg(c); c.met = true; c.space = me.space; c.hp = c.maxHp = 1e9;
    const Z = []; for (let i = 0; i < ${N}; i++) { const a = i / ${N} * 6.283, d = ${N} > 1 ? 2.2 : 2.2; const z = addCitizen(px + Math.cos(a) * d, pz + Math.sin(a) * d, A, 'citizen'); makeZombie(z); z.space = me.space; Z.push(z); }
    window.__S = { dmg: 0, hits: 0, t0: clock, c, Z, shots: 0, st: [] }; { const oS = chShotgun; chShotgun = (cc, zz) => { if (cc === c) window.__S.st.push(+(clock - window.__S.t0).toFixed(2)); oS(cc, zz); }; const oF = shoot; shoot = (cc, zz) => { if (cc === c) window.__S.st.push('b' + (clock - window.__S.t0).toFixed(2)); oF(cc, zz); }; } /*__shots*/
    const o = landHit; landHit = (a, v, d) => { if (v === me || Z.includes(v)) { const h = v.hp; o(a, v, d); const lost = Math.max(0, h - v.hp); if (a === c && v !== me) { window.__S.dmg += lost; window.__S.hits++; (window.__S.who = window.__S.who || []).push(v === me ? 'me' : Z.indexOf(v)); } v.hp = v.maxHp; v.dead = false; return; } o(a, v, d); if (v === c) c.hp = c.maxHp; };
    me.hp = me.maxHp = 1e9; return 'start ' + Z.filter(isZombie).length; })()`), [sg, N]);
  // 게임 시간 10초 — 1/30초씩 직접 돌린다 (실제 화면 루프는 멈춤)
  await p.evaluate(() => window.__rd.ev(`(() => { paused = true; for (let i = 0; i < 300; i++) stepWorld(1 / 30); })()`));
  const r = await p.evaluate(() => window.__rd.ev(`(() => { const S = window.__S; return { t: +(clock - S.t0).toFixed(2), dmg: +S.dmg.toFixed(1), hits: S.hits, alive: S.Z.filter((z) => isZombie(z) && !z.dead).length, police: S.c.hp > 0, st: S.st.join(','), who: (S.who || []).join(',') }; })()`));
  const line = (sg ? '샷건' : '일반') + ' vs ' + N + ' #' + rep + ' ' + r0 + ' ' + JSON.stringify(r); console.log(line); out.push(line);
  await ctx.close(); }
  await b.close(); })();
