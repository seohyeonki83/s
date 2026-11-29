// 같은 판 안에서 패치를 켰다 껐다 번갈아 잰다: node perf/ab.js <variant> <idle|walk|fight> <allies> <patch>
const { chromium } = require('playwright');
const file = process.argv[2], SC = process.argv[3] || 'walk', NA = +(process.argv[4] || 150), PT = process.argv[5] || 'none';
const PATCHES = {
  none: ``,
  lod: ``,   // c620부터: window.__lodOff 로 생각 예산제 · 충돌 줄이기를 끄고 켠다
  think2: `{ const UZ = updateZombie; let fr = 0, lastF = -1; updateZombie = (z, dt) => { if (!window.__on || z === me || z.mode !== 'free') return UZ(z, dt); if (objFrame !== lastF) { lastF = objFrame; fr++; } if (z.thK === undefined) z.thK = Math.floor(Math.random() * 2); if (((fr + z.thK) & 1) === 0) UZ(z, dt * 2); }; }`,
  think3: `{ const UZ = updateZombie; let fr = 0, lastF = -1; updateZombie = (z, dt) => { if (!window.__on || z === me || z.mode !== 'free') return UZ(z, dt); if (objFrame !== lastF) { lastF = objFrame; fr++; } if (z.thK === undefined) z.thK = Math.floor(Math.random() * 3); if ((fr + z.thK) % 3 === 0) UZ(z, dt * 3); }; }`,
  think4: `{ const UZ = updateZombie; let fr = 0, lastF = -1; updateZombie = (z, dt) => { if (!window.__on || z === me || z.mode !== 'free') return UZ(z, dt); if (objFrame !== lastF) { lastF = objFrame; fr++; } if (z.thK === undefined) z.thK = Math.floor(Math.random() * 4); if (((fr + z.thK) & 3) === 0) UZ(z, dt * 4); }; }`,
  collide2: `{ const CO = collide; let k = 0; collide = (dt) => { if (!window.__on) return CO(dt); if ((k++ & 1) === 0) CO(dt * 2); }; }`,
  slot: `{ window.__sb = []; const S0 = slotOf, src = S0.toString().replace('else for (const C of buildings) {', 'else for (const C of chBNear(x - 4, y - 4, x + 4, y + 4, window.__sb)) {'); if (src === S0.toString()) throw new Error('slot patch miss'); const S1 = eval('(' + src + ')'); slotOf = (z) => window.__on ? S1(z) : S0(z); }`,
  rays32: `{ const D0 = drawVision, src = D0.toString().replace('CHAPTER && eyes.length > 60 ? 60 : ALLY_RAYS', '32'); if (src === D0.toString()) throw new Error('rays patch miss'); const D1 = eval('(' + src + ')'); drawVision = (e) => window.__on ? D1(e) : D0(e); }`,
  vis2: `{ const D0 = drawVision; let k = 0; drawVision = (e) => { if (!window.__on) return D0(e); if ((k++ & 1) === 0) D0(e); }; }`,
  vis3: `{ const D0 = drawVision; let k = 0; drawVision = (e) => { if (!window.__on) return D0(e); if ((k++ % 3) === 0) D0(e); }; }`,
  merge: `{ const D0 = drawVision, src = D0.toString().replace('Math.min(2.6, EYE_MERGE + (eyes.length - 40) / 60)', '4.2'); if (src === D0.toString()) throw new Error('merge patch miss'); const D1 = eval('(' + src + ')'); drawVision = (e) => window.__on ? D1(e) : D0(e); }`,
  nofx: `{ const PF = puff; puff = (...a) => { const f = PF(...a); if (window.__on) { f.life = Math.min(f.life, 0.001); f.s.visible = false; } return f; }; }`,
};
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  if (PT === 'hypot') await ctx.addInitScript(() => { const H0 = Math.hypot; Math.hypot = (a, b, c) => window.__on ? (c === undefined ? Math.sqrt(a * a + b * b) : Math.sqrt(a * a + b * b + c * c)) : (c === undefined ? H0(a, b) : H0(a, b, c)); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 2).join(' | ')));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + file + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(600);
  const made = await p.evaluate(({ SC, NA }) => window.__rd.ev(`(() => {
    me.hp = me.maxHp = 1e9; paused = true; window.__noRender = true; window.__on = false; window.__lodOff = true;
    chNoMix = true; let made = 0;
    for (let i = 0; made < ${NA} && i < ${NA} * 8 + 40; i++) { const a = i * 2.399, r = 1.3 + 0.5 * Math.sqrt(i) * 1.5, x = me.foot.x + Math.cos(a) * r, z = me.foot.z + Math.sin(a) * r; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), ''); c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (!zombies.includes(c)) zombies.push(c); made++; }
    let foes = 0;
    if ('${SC}' === 'fight') { for (let i = 0; foes < 24 && i < 400; i++) { const x = me.foot.x + 7 + (i % 6) * 1.2 + Math.random() * 0.3, z = me.foot.z - 3 + Math.floor(i / 6) % 6 * 1.2; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), foes % 3 === 2 ? 'soldier' : 'police'); c.sleep = false; c.met = true; c.hp = c.maxHp = 1e8; foes++; } }
    chNoMix = false; window.__sc = '${SC}'; window.__k = 0;
    window.__one = () => { const k = window.__k++; paused = false; me.hp = me.maxHp;
      if (window.__sc === 'walk') { pid = 1; const ph = Math.floor(k / 180) % 2; move.set(ph ? -1 : 1, 0); } else { pid = null; move.set(0, 0); }
      for (const z of zombies) if (z !== me && z.hp < z.maxHp * 0.6) z.hp = z.maxHp * 0.6;
      stepWorld(1 / 60); };
    return [made, foes]; })()`), { SC, NA });
  for (const k of PT.split('+')) if (PATCHES[k]) await p.evaluate((code) => window.__rd.ev(code), PATCHES[k]);
  await p.evaluate(() => { for (let i = 0; i < 180; i++) window.__one(); });
  const res = await p.evaluate(() => {
    const acc = [{ n: 0, tot: 0, ph: {}, pd: {} }, { n: 0, tot: 0, ph: {}, pd: {} }], W = 60, ROUNDS = 16;
    for (let r = 0; r < ROUNDS; r++) for (const on of (r & 1 ? [1, 0] : [0, 1])) {
      window.__on = !!on; window.__lodOff = !on; for (let i = 0; i < 6; i++) window.__one();   // 바꾼 직후 몇 걸음은 버린다
      for (const k in window.__ph) delete window.__ph[k]; for (const k in window.__pd) delete window.__pd[k];
      const t = performance.now(); for (let i = 0; i < W; i++) window.__one(); const A = acc[on]; A.tot += performance.now() - t; A.n += W;
      for (const k in window.__ph) A.ph[k] = (A.ph[k] || 0) + window.__ph[k]; for (const k in window.__pd) A.pd[k] = (A.pd[k] || 0) + window.__pd[k];
    }
    const fin = (A) => { const o = { tot: +(A.tot / A.n).toFixed(3), ph: {}, pd: {} }; for (const k in A.ph) o.ph[k] = +(A.ph[k] / A.n).toFixed(3); for (const k in A.pd) o.pd[k] = +(A.pd[k] / A.n).toFixed(3); return o; };
    return { off: fin(acc[0]), on: fin(acc[1]) };
  });
  const g = (o, k) => o.ph[k] || 0, gd = (o, k) => o.pd[k] || 0;
  const row = (o) => `total ${o.tot.toFixed(2)} | 좀비판단 ${g(o, '07 좀비판단').toFixed(2)} | 사람판단 ${g(o, '08 사람판단').toFixed(2)} | 몸충돌 ${g(o, '12 몸충돌').toFixed(2)} | 벽충돌 ${g(o, '14 벽충돌').toFixed(2)} | draw ${g(o, '22 그림준비(draw)').toFixed(2)} (시야 ${gd(o, 'd 시야(광선)').toFixed(2)} · 몸그림 ${gd(o, 'g 몸그림(전체몸)').toFixed(2)}) | 이펙트 ${g(o, '24 이펙트').toFixed(2)}`;
  console.log(`${SC} ${NA} [${PT}] made ${made}\n  끔: ${row(res.off)}\n  켬: ${row(res.on)}\n  차이: ${(res.off.tot - res.on.tot).toFixed(2)}ms (${((1 - res.on.tot / res.off.tot) * 100).toFixed(0)}%)` + (errs.length ? '\n  ERR ' + errs.slice(0, 2).join(' / ') : ''));
  require('fs').writeFileSync(__dirname + '/ab_' + SC + '_' + NA + '_' + PT + '.json', JSON.stringify(res));
  await b.close();
})();
