const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const ev = (c) => p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message; } }, c);
  await ev(`(() => { window.__L = []; const o = landHit; landHit = (a, v, d) => { if (v === me && a) { const before = me.hp; me.hp = 1e9; o(a, v, d); const t = a.guard ? '노랑' : a.vig ? '빨강' : a.attacker ? '주황' : a.sg ? '샷건' : a.robot ? '사각' : a.soldier ? '군인' : a.police ? '경찰' : '기타'; window.__L.push([t, +(1e9 - me.hp).toFixed(2)]); me.hp = before; return; } return o(a, v, d); }; return 1; })()`);
  for (let k = 0; k < 6; k++) { await ev(`(() => { me.hp = me.maxHp = 1e9; for (const c of bodies) if (c.kind === 'citizen' && !c.dead && (c.guard || c.attacker) && !c.boss) { c.lungeVictim = me; c.lungeT = LUNGE_IN - 0.001; } return 1; })()`); await p.waitForTimeout(150); }
  console.log(await ev(`(() => { const P = bodies.find((c) => c.kind === 'citizen' && !c.dead && !c.guard && !c.attacker && !c.boss) ; if (!P) return 'noP'; const mk = (o) => Object.assign(Object.create(P), { police: true, soldier: false, robot: false, turret: false, gtCar: false, sniper: false, sg: false, attacker: false, guard: false, vig: false }, o);
    try { shoot(mk({}), me); } catch (e) {} try { shoot(mk({ soldier: true }), me); } catch (e) {} try { shoot(mk({ soldier: true, robot: true }), me); } catch (e) {}
    try { const S = mk({ sg: true }); S.foot = { x: me.foot.x + 1, z: me.foot.z }; S.x = S.foot.x; S.z = S.foot.z; S.face = Math.PI; chShotgun(S, me); } catch (e) { window.__E = e.message; }
    return 1; })()`));
  console.log(await ev(`(() => { const g = {}; for (const [k, d] of window.__L) (g[k] = g[k] || new Set()).add(d); const hp = {}; for (const c of bodies) if (c.kind === 'citizen' && !c.dead && !c.boss) { const t = c.guard ? '노랑' : c.vig ? '빨강' : c.attacker ? '주황' : c.sg ? '샷건' : c.robot ? '사각' : c.soldier ? '군인' : c.police ? '경찰' : null; if (t) (hp[t] = hp[t] || new Set()).add(+c.maxHp.toFixed(1)); } return JSON.stringify({ dmg: Object.fromEntries(Object.entries(g).map(([k, s]) => [k, [...s].slice(0, 4)])), hp: Object.fromEntries(Object.entries(hp).map(([k, s]) => [k, [...s].slice(0, 4)])), sg: +(25 * 1.05 * (window.__V || 1)).toFixed(3) }); })()`), errs.slice(0, 2));
  await b.close(); })();
