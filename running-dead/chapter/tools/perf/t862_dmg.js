const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const ev = (c) => p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message; } }, c);
  console.log(await ev(`(() => { window.__L = []; const o = landHit; landHit = (a, v, d) => { if (v === me && a && a.kind === 'citizen') { const before = me.hp; me.hp = 1e9; o(a, v, d); window.__L.push([a.guard ? '노랑' : a.vig ? '빨강' : a.attacker ? '주황' : a.police ? '경찰' : '기타', +(1e9 - me.hp).toFixed(2)]); me.hp = before; return; } return o(a, v, d); }; return 'hooked'; })()`));
  for (let k = 0; k < 6; k++) {
    await ev(`(() => { me.hp = me.maxHp = 1e9; for (const c of bodies) if (c.kind === 'citizen' && !c.dead && (c.guard || c.attacker) && !c.boss) { c.lungeVictim = me; c.lungeT = LUNGE_IN - 0.001; } return 1; })()`);
    await p.waitForTimeout(150);
  }
  console.log(await ev(`(() => { const g = {}; for (const [k, d] of window.__L) { (g[k] = g[k] || new Set()).add(d); } return JSON.stringify(Object.fromEntries(Object.entries(g).map(([k, s]) => [k, [...s].slice(0, 5)]))); })()`), errs.slice(0, 2));
  await b.close(); })();
