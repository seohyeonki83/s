const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); if (process.argv[4]) await ctx.addInitScript((s) => { window.__seed = s; }, +process.argv[4]);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800); await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(1500);
  const r = await p.evaluate(() => window.__rd.ev(`JSON.stringify({ zones: CH_MAP.zones, world: !!CH_MAP.world, spots: (CH_MAP.spots || []).map((s) => [s.k, s.at ? s.at[0] : s.ring[0], s.at ? s.at[1] : s.ring[1]]), blds: buildings.map((B) => [B.x0, B.z0, B.x1, B.z1]), me: [me.foot.x, me.foot.z], P: [...new Set([...bodies, ...chDormB])].filter((c) => c.kind === "citizen" && !c.boss).map((c) => [+c.foot.x.toFixed(1), +c.foot.z.toFixed(1), c.police ? (c.military ? "M" : "P") : c.vig ? 'R' : c.attacker ? 'O' : c.guard ? 'Y' : 'W', c.spotK || '', (c.space || spaceOf(c.foot.x, c.foot.z)) ? 1 : 0]) })`));
  require('fs').writeFileSync(process.argv[3], r); console.log('ok', errs.slice(0, 2)); await b.close(); })();
