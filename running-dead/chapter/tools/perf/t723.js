const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); p.on('pageerror', (e) => errs.push(e.message));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/var/c619_e.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 60000 });
console.log(await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; window.__noRender = true; const p0 = pickups.length; let n = 0;
  for (let k = 0; k < 5; k++) { const x = me.foot.x + 1.2, z = me.foot.z; const c = addCitizen(x, z, square(x, z), 'sniper'); c.hp = 0; for (let i = 0; i < 300 && bodies.includes(c) && c.kind === 'citizen'; i++) { paused = false; me.hp = me.maxHp; stepWorld(1 / 30); } if (c.kind !== 'citizen' || !bodies.includes(c)) n++; }
  return '저격수 ' + n + '명 감염 · 새로 생긴 장비 ' + pickups.slice(p0).filter((q) => ITEM[q.kind] && ITEM[q.kind].passive).length + '개 (0이어야)'; })()`)));
console.log('errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
