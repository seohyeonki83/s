// 동료 수별 계산 시간: node perf/army2.js <variant> <idle|walk|fight> <allies> [prof]
const { chromium } = require('playwright');
const file = process.argv[2], SC = process.argv[3] || 'walk', NA = +(process.argv[4] || 60), PROF = process.argv[5] === 'prof';
const PATCH = (process.argv[6] || '').split(',').filter(Boolean);
const PATCHES = {
  think2: `{ const UZ = updateZombie; let fr = 0, lastF = -1; updateZombie = (z, dt) => { if (objFrame !== lastF) { lastF = objFrame; fr++; } if (z === me || z.mode !== 'free') return UZ(z, dt); if (z.thK === undefined) z.thK = Math.floor(Math.random() * 2); if (((fr + z.thK) & 1) === 0) UZ(z, dt * 2); }; }`,
  think3: `{ const UZ = updateZombie; let fr = 0, lastF = -1; updateZombie = (z, dt) => { if (objFrame !== lastF) { lastF = objFrame; fr++; } if (z === me || z.mode !== 'free') return UZ(z, dt); if (z.thK === undefined) z.thK = Math.floor(Math.random() * 3); if ((fr + z.thK) % 3 === 0) UZ(z, dt * 3); }; }`,
  eyes: `{ const DV = drawVision, buf = []; drawVision = (eyes) => { if (eyes.length <= 24) return DV(eyes); let gx = 0, gz = 0; for (const z of eyes) { gx += z.foot.x; gz += z.foot.z; } gx /= eyes.length; gz /= eyes.length; const S = 20, best = new Array(S).fill(null), bd = new Array(S).fill(-1); buf.length = 0; for (const z of eyes) { if (z === me) { buf.push(z); continue; } if (z.space !== me.space) { buf.push(z); continue; } const dx = z.foot.x - gx, dz = z.foot.z - gz, d = dx * dx + dz * dz, k = Math.floor((Math.atan2(dz, dx) + Math.PI) / (2 * Math.PI) * S) % S; if (d > bd[k]) { bd[k] = d; best[k] = z; } } for (const z of best) if (z) buf.push(z); return DV(buf); }; }`,
  collide2: `{ const CO = collide; let k = 0; collide = (dt) => { if ((k++ & 1) === 0) CO(dt * 2); }; }`,
  slot: `{ window.__sb = []; const src = slotOf.toString().replace('else for (const C of buildings) {', 'else for (const C of chBNear(x - 4, y - 4, x + 4, y + 4, window.__sb)) {'); if (src === slotOf.toString()) throw new Error('slot patch miss'); slotOf = eval('(' + src + ')'); }`,
  nofx: `{ const PF = puff; let n = 0; puff = (...a) => { const f = PF(...a); f.s.visible = false; return f; }; }`,
};

(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; }); if (PATCH.includes('hypot')) await ctx.addInitScript(() => { Math.hypot = (a, b, c) => c === undefined ? Math.sqrt(a * a + b * b) : Math.sqrt(a * a + b * b + c * c); });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 2).join(' | ')));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + file + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 });
  await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))));
  await p.waitForTimeout(600);
  const made = await p.evaluate(({ SC, NA }) => window.__rd.ev(`(() => {
    me.hp = me.maxHp = 1e9; paused = true; window.__noRender = true;
    chNoMix = true; let made = 0;
    for (let i = 0; made < ${NA} && i < ${NA} * 8 + 40; i++) { const a = i * 2.399, r = 1.3 + 0.5 * Math.sqrt(i) * 1.5, x = me.foot.x + Math.cos(a) * r, z = me.foot.z + Math.sin(a) * r; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), ''); c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (!zombies.includes(c)) zombies.push(c); made++; }
    let foes = 0;
    if ('${SC}' === 'fight') { for (let i = 0; foes < 24 && i < 400; i++) { const x = me.foot.x + 7 + (i % 6) * 1.2 + Math.random() * 0.3, z = me.foot.z - 3 + Math.floor(i / 6) % 6 * 1.2; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), foes % 3 === 2 ? 'soldier' : 'police'); c.sleep = false; c.met = true; c.hp = c.maxHp = 1e8; c.perfFoe = true; foes++; } }
    chNoMix = false;
    window.__sc = '${SC}'; window.__k = 0;
    window.__one = () => { const k = window.__k++; paused = false; me.hp = me.maxHp;
      if (window.__sc === 'walk') { pid = 1; const ph = Math.floor(k / 180) % 2; move.set(ph ? -1 : 1, 0); } else { pid = null; move.set(0, 0); }
      for (const z of zombies) if (z !== me && z.hp < z.maxHp * 0.6) z.hp = z.maxHp * 0.6;
      stepWorld(1 / 60); };
    return [made, foes]; })()`), { SC, NA });
  for (const k of PATCH) if (PATCHES[k]) await p.evaluate((code) => window.__rd.ev(code), PATCHES[k]);
  await p.evaluate(() => { for (let i = 0; i < 150; i++) window.__one(); });
  const run = (n, ren) => p.evaluate(({ n, ren }) => { window.__noRender = !ren; for (const k in window.__ph) delete window.__ph[k]; for (const k in window.__pd) delete window.__pd[k]; const t = performance.now(); for (let i = 0; i < n; i++) window.__one(); const tot = (performance.now() - t) / n; const ph = {}, pd = {}; for (const k in window.__ph) ph[k] = +(window.__ph[k] / n).toFixed(3); for (const k in window.__pd) pd[k] = +(window.__pd[k] / n).toFixed(3); return { tot: +tot.toFixed(3), ph, pd }; }, { n, ren });
  let cdp = null;
  if (PROF) { cdp = await p.context().newCDPSession(p); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 100 }); await cdp.send('Profiler.start'); }
  const N = 480, logic = await run(N, false);
  let profOut = null;
  if (PROF) {
    const { profile } = await cdp.send('Profiler.stop');
    const dt = profile.timeDeltas, ids = profile.samples, self = new Map(), byId = new Map(), parent = new Map();
    for (const n of profile.nodes) { byId.set(n.id, n); for (const c of n.children || []) parent.set(c, n.id); }
    for (let i = 0; i < ids.length; i++) self.set(ids[i], (self.get(ids[i]) || 0) + dt[i]);
    const selfF = {}, inclF = {};
    for (const [id, us] of self) { const n = byId.get(id), name = n.callFrame.functionName || '(anon:' + (n.callFrame.lineNumber + 1) + ')'; selfF[name] = (selfF[name] || 0) + us; const seen = new Set(); let cur = id; while (cur !== undefined) { const m = byId.get(cur), nm = m.callFrame.functionName || '(anon:' + (m.callFrame.lineNumber + 1) + ')'; if (!seen.has(nm)) { seen.add(nm); inclF[nm] = (inclF[nm] || 0) + us; } cur = parent.get(cur); } }
    const top = (o, k) => Object.entries(o).sort((a, c) => c[1] - a[1]).slice(0, k).map(([n, us]) => [n, +(us / 1000 / N).toFixed(3)]);
    profOut = { self: top(selfF, 45), incl: top(inclF, 60) };
  }
  const info = await p.evaluate(() => { window.__noRender = false; window.__one(); const ri = window.__ri.render; const sc = window.__scene; let vis = 0; const walk = (o) => { if (!o.visible) return; vis++; for (const c of o.children) walk(c); }; walk(sc); const R = window.__rd; const cnt = { bodies: R.bodies.length, awake: R.bodies.filter((c) => c.kind === 'citizen' && !c.sleep).length, ally: R.bodies.filter((c) => c.kind === 'ally').length }; return { calls: ri.calls, tris: ri.triangles, vis, cnt }; });
  await p.evaluate(() => { const ren = window.__ren; window.__sz = [ren.domElement.width, ren.domElement.height]; ren.setSize(39, 84, false); });
  const tiny = await run(90, true);
  await p.evaluate(() => { window.__ren.setSize(window.__sz[0], window.__sz[1], false); });
  const out = { file, SC, NA, made, logic: logic.tot, ph: logic.ph, pd: logic.pd, renderTiny: tiny.ph['28 화면그리기(render)'], info, prof: profOut, errs: errs.slice(0, 3) };
  require('fs').writeFileSync(__dirname + '/army2_' + file + '_' + SC + '_' + NA + (PROF ? '_prof' : '') + (PATCH.length ? '_' + PATCH.join('+') : '') + '.json', JSON.stringify(out));
  console.log(JSON.stringify({ SC, NA, patch: PATCH.join('+'), made, logic: logic.tot, renderTiny: out.renderTiny, calls: info.calls, vis: info.vis, cnt: info.cnt, errs: errs.slice(0, 2) }));
  await b.close();
})();
