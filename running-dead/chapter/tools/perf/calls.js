// 그리기 호출이 어디서 나오나: node perf/calls.js <variant> <scenario> <allies>
const { chromium } = require('playwright');
const file = process.argv[2], SC = process.argv[3] || 'fight', NA = +(process.argv[4] || 150);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + file + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(600);
  const out = await p.evaluate(({ SC, NA }) => window.__rd.ev(`(() => {
    me.hp = me.maxHp = 1e9; paused = true; window.__noRender = true;
    chNoMix = true; let made = 0;
    for (let i = 0; made < ${NA} && i < ${NA} * 8 + 40; i++) { const a = i * 2.399, r = 1.3 + 0.5 * Math.sqrt(i) * 1.5, x = me.foot.x + Math.cos(a) * r, z = me.foot.z + Math.sin(a) * r; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), ''); c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (!zombies.includes(c)) zombies.push(c); made++; }
    let foes = 0;
    if ('${SC}' === 'fight') { for (let i = 0; foes < 24 && i < 400; i++) { const x = me.foot.x + 7 + (i % 6) * 1.2 + Math.random() * 0.3, z = me.foot.z - 3 + Math.floor(i / 6) % 6 * 1.2; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), foes % 3 === 2 ? 'soldier' : 'police'); c.sleep = false; c.met = true; c.hp = c.maxHp = 1e8; foes++; } }
    chNoMix = false;
    for (let k = 0; k < 400; k++) { paused = false; me.hp = me.maxHp; if ('${SC}' === 'walk') { pid = 1; move.set(Math.floor(k / 180) % 2 ? -1 : 1, 0); } for (const z of zombies) if (z !== me && z.hp < z.maxHp * 0.6) z.hp = z.maxHp * 0.6; stepWorld(1 / 60); }
    window.__noRender = false; paused = false; stepWorld(1 / 60); paused = true;
    const tag = new Map(), T = (o, l) => { if (!o) return; o.traverse((q) => { if (!tag.has(q)) tag.set(q, l); }); };
    for (const b of bodies) { const k = b.kind === 'ally' ? '동료' : b === me ? '나' : b.kind === 'citizen' ? '사람' : '사물(' + b.kind + ')'; T(b.hpBar, k + ' 체력바'); T(b.icon, k + ' 머리표시'); T(b.gauge, k + ' 감염시계'); T(b.mark, k + ' 조준표시'); T(b.tracer, k + ' 총알선'); T(b.tracer2, k + ' 총알선'); T(b.ring, k + ' 테두리'); if (b.mesh) { for (const c of b.mesh.children) T(c, k + ' 몸 장식(총 등)'); tag.set(b.mesh, k + ' 몸(묶음 밖)'); } }
    for (const c of cars) { T(c.g, '차'); if (c.obj && c.obj.hpBar) T(c.obj.hpBar, '차 체력바'); }
    T(chBatch, '몸 묶음(한 번에)'); T(visMask, '시야'); T(fog, '시야');
    const cnt = {}; let draws = 0;
    const vis = (o) => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
    scene.traverse((o) => { if (!(o.isMesh || o.isSprite || o.isLine || o.isPoints)) return; if (!vis(o)) return; if (o.isMesh && o.layers.mask === 2) return; if (o.isInstancedMesh && !o.count) return; const l = tag.get(o) || (o.isSprite ? '이펙트·표시(스프라이트)' : '맵·기타'); cnt[l] = (cnt[l] || 0) + 1; draws++; });
    const allies = bodies.filter((b) => b.kind === 'ally'), bars = allies.filter((b) => b.hpBar && b.hpBar.visible).length, batched = chBatch.count;
    return JSON.stringify({ made, calls: renderer.info.render.calls, visibleDrawables: draws, cnt, allies: allies.length, allyBarsShown: bars, batched, hpBarKids: allies[0] && allies[0].hpBar ? allies[0].hpBar.children.length : 0 }); })()`), { SC, NA });
  console.log(out); if (errs.length) console.log('ERR', errs.slice(0, 3));
  await b.close();
})();
