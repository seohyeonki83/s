const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(); p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n')[1]));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/var/c617_e.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 60000 });
await p.evaluate(() => document.querySelectorAll('.okBtn').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
console.log(await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; window.__noRender = true; chSf.on = true;
  chNoMix = true; for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283, x = me.foot.x + Math.cos(a) * 1.6, zz = me.foot.z + Math.sin(a) * 1.6; const c = addCitizen(x, zz, square(x, zz), ''); c.sleep = false; makeZombie(c); if (!zombies.includes(c)) zombies.push(c); c.hp = c.maxHp = 1e6; } chNoMix = false;
  for (let i = 0; i < 30 * 30 && !chTanks.length; i++) { paused = false; me.hp = me.maxHp; if (!chSf.boss && i % 30 === 0) chSf.T = Math.max(chSf.T, chSfAt(chSf.n + 1) - 0.05); stepWorld(1 / 30); document.querySelectorAll('.sqx').forEach((e) => e.remove()); for (const w of teamWait) w.hold = false; }
  const T = chTanks[0]; for (let i = 0; i < 30 * 40; i++) { paused = false; me.hp = me.maxHp; T.obj.hp = T.obj.maxHp; stepWorld(1 / 30); if (Math.hypot(T.x - me.foot.x, T.z - me.foot.z) < 7 && T.gtP.shotT >= 0) break; }
  window.__noRender = false; return '보스 ' + (T.gt ? '건트럭' : '?') + ' 거리 ' + Math.hypot(T.x - me.foot.x, T.z - me.foot.z).toFixed(1); })()`)));
await p.waitForTimeout(300);
await p.evaluate(() => window.__rd.ev(`(() => { paused = true; const T = chTanks[0]; window.__camK = 1.25; draw(0); place(); renderer.render(scene, camera); renderer.render = () => {}; })()`));
console.log('겹친 알림', await p.evaluate(() => [...document.querySelectorAll('.sqx, .sqx *')].length)); await p.evaluate(() => document.querySelectorAll('.sqx').forEach((e) => e.remove())); await p.screenshot({ path: __dirname + '/shots/c617_fight.png' });
console.log(await p.evaluate(() => window.__rd.ev(`(() => { window.__noRender = true; const T = chTanks[0]; breakObj(T.obj); let i = 0; for (; i < 30 * 120 && !chSf.won; i++) { paused = false; me.hp = me.maxHp; stepWorld(1 / 30); if (i % 30 === 0) for (const b of bodies) if (b.kind === 'citizen' && b.tkU && b.hp > 0) { b.hp = 0; } }
  return '트럭 부순 뒤 ' + (i / 30).toFixed(1) + '초에 클리어 ' + chSf.won + ' · 터렛 남았나 ' + !!T.gtP; })()`)));
console.log('errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
