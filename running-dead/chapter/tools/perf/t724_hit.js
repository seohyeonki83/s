const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const r = await p.evaluate(() => window.__rd.ev(`(() => { const out = []; const A = { x0: -1, z0: -1, x1: 1, z1: 1 }; chNoMix = true;
    for (const t of ['guard', 'attacker', 'vig']) { const c = addCitizen(me.foot.x + 0.8, me.foot.z, A, t === 'vig' ? 'attacker' : t); if (t === 'vig') chVig(c); const h0 = me.hp = me.maxHp; c.lungeVictim = me; c.lungeT = 0; const dt = 0.12, before = 0; me.missAt = -1;
      const b = c; const v = me; landHit(b, v, (CHAPTER && b.attacker ? (b.boss ? CH_DMG_RED : b.vig ? 35 * 0.95 / (CH_EMUL * CH_E7) : 30 * 0.95 / (CH_EMUL * CH_E7)) : 15 * 0.95 / (CH_EMUL * CH_E7)) * (b.dmgK || 1)); out.push(t + ' ' + (h0 - me.hp).toFixed(2)); bodies.splice(bodies.indexOf(c), 1); scene.remove(c.mesh); }
    return out.join(' | '); })()`));
  console.log(r); await b.close(); })();
