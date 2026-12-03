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
  const M = `(() => { const s = __s; if (!chLz[0] || !chLz[0].core.visible) return 'off'; const W = innerWidth, H = innerHeight, P = (v) => { const q = v.clone().project(camera); return [(q.x + 1) * W / 2, (1 - q.y) * H / 2]; };
    const c = P(chMid(s, new THREE.Vector3())), g = new THREE.Vector3(CH_MUZ.sniper, 0, 0); s.aimGun.localToWorld(g); const m = P(g), t = P(chMid(s.lzZ, new THREE.Vector3()));
    const pa = chLz[0].core.geometry.attributes.position, l0 = P(new THREE.Vector3(pa.getX(0), pa.getY(0), pa.getZ(0)).add(new THREE.Vector3(pa.getX(1), pa.getY(1), pa.getZ(1))).multiplyScalar(0.5));
    const ux = m[0] - c[0], uy = m[1] - c[1], ul = Math.hypot(ux, uy), off = (x) => Math.abs((x[0] - c[0]) * uy - (x[1] - c[1]) * ux) / ul;
    return JSON.stringify({ 총길이px: +ul.toFixed(1), 대상과총줄어긋남px: +off(t).toFixed(3), 레이저시작과총구px: +Math.hypot(l0[0] - m[0], l0[1] - m[1]).toFixed(3), 포인터와대상px: +Math.hypot(P(chLz[0].dot.position)[0] - t[0], P(chLz[0].dot.position)[1] - t[1]).toFixed(3), 포인터보임: chLz[0].dot.visible, 거리: +Math.hypot(s.lzZ.foot.x - s.foot.x, s.lzZ.foot.z - s.foot.z).toFixed(2) }); })()`;
  for (const [dx, dz] of [[3, 1]]) { await ev(`(() => { __s.foot.x = me.foot.x + ${dx}; __s.foot.z = me.foot.z + ${dz}; __s.stunT = 0; return 1; })()`); await unp(); await p.waitForTimeout(400); console.log(dx, dz, await ev(M)); }
  console.log(await ev('JSON.stringify(chLz.map((l) => [l.core.visible, ...Array.from(l.core.geometry.attributes.position.array).map((v) => +v.toFixed(1))]))')); console.log(await ev('JSON.stringify(bodies.filter((b) => b.sniper && b.kind === "citizen").map((b) => [+b.foot.x.toFixed(1), +b.foot.z.toFixed(1), b.mark && b.mark.visible, chLzOn(b), b === __s]))')); console.log(await ev('JSON.stringify([me.foot.x, me.foot.z].map((v) => +v.toFixed(1)))'));
  await p.screenshot({ path: process.argv[3] });
  console.log('errs', JSON.stringify(errs)); await b.close(); })();
