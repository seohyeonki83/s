// 시야를 실제로 그리는 눈 수 · 삼각형 수: node perf/eyes.js <variant> <scenario> <allies>
const { chromium } = require('playwright');
const file = process.argv[2], SC = process.argv[3] || 'walk', NA = +(process.argv[4] || 150);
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
    chNoMix = false;
    let wr = 0; const WR = wallRay; wallRay = (x, z, dx, dz, max, list) => { wr++; return WR(x, z, dx, dz, max, list); };
    let sK = 0, sT = 0, sW = 0, sF = 0, n = 0, sArea = 0;
    for (let k = 0; k < 480; k++) { paused = false; me.hp = me.maxHp; if ('${SC}' === 'walk') { pid = 1; move.set(Math.floor(k / 180) % 2 ? -1 : 1, 0); } wr = 0; stepWorld(1 / 60);
      if (k >= 120) { n++; sK += kept.length; sF += full.length; sT += visGeo.drawRange.count / 3; sW += wr; let a = 0; for (const z of kept) a += Math.PI * z.sense * z.sense; sArea += a / (Math.PI * me.sense * me.sense); } }
    return JSON.stringify({ made, eyes: zombies.length, keptAvg: +(sK / n).toFixed(1), fullCircleAvg: +(sF / n).toFixed(1), trisAvg: Math.round(sT / n), wallRaysPerFrame: Math.round(sW / n), overdrawInMyCircles: +(sArea / n).toFixed(1), armyK: +armyK.toFixed(2), sense: +me.sense.toFixed(2) }); })()`), { SC, NA });
  console.log(SC, NA, out); if (errs.length) console.log('ERR', errs.slice(0, 3));
  await b.close();
})();
