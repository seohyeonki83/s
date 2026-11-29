const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 }); await ctx.addInitScript(() => { window.__seed = 145421; });
const p = await ctx.newPage(); p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n')[1]));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
await p.goto('file://' + __dirname + '/var/c620_pm.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 60000 });
await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(600);
console.log(await p.evaluate(() => window.__rd.ev(`(() => { me.hp = me.maxHp = 1e9; window.__noRender = true; paused = true;
  chNoMix = true; let made = 0;
  for (let i = 0; made < 150 && i < 1400; i++) { const a = i * 2.399, r = 1.3 + 0.5 * Math.sqrt(i) * 1.5, x = me.foot.x + Math.cos(a) * r, z = me.foot.z + Math.sin(a) * r; if (spaceOf(x, z) || !freeSpot(x, z, null)) continue; const c = addCitizen(x, z, square(x, z), ''); c.sleep = false; c.met = true; makeZombie(c); c.sleep = false; if (!zombies.includes(c)) zombies.push(c); made++; }
  chNoMix = false;
  let mv = 0, n = 0, skipSum = 0, fr = 0, maxWait = 0;
  for (let k = 0; k < 420; k++) { paused = false; me.hp = me.maxHp; pid = 1; move.set(k < 240 ? 1 : 0, k < 240 ? 0 : -1); stepWorld(1 / 60); document.querySelectorAll('#pick, .sqx, #misx').forEach((e) => e.remove()); lvOpen = false; chMisQ.length = 0;
    if (k > 60) { fr++; for (const z of zombies) { if (z === me) continue; if (z.thSkip) skipSum++; if ((z.thWait || 0) > maxWait) maxWait = z.thWait; mv += z.vel.length(); n++; } } }
  window.__noRender = false; document.querySelectorAll('#pick, .sqx, #misx').forEach((e) => e.remove()); paused = true; draw(0); place(); renderer.render(scene, camera);
  return '동료 ' + (zombies.length - 1) + ' · 걸음마다 쉬는 동료 평균 ' + (skipSum / fr).toFixed(1) + ' · 가장 오래 쉰 걸음 ' + maxWait + ' · 평균 속도 ' + (mv / n).toFixed(2); })()`)));
await p.screenshot({ path: __dirname + '/shots/c620_horde.png' });
// 재는 글자: 버전 글자를 눌러 켠다 (실시간으로 1.5초 돌린다)
await p.evaluate(() => { window.__rd.ev('paused = false; pid = 1; move.set(1, 0);'); document.getElementById('ver').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })); });
await p.waitForTimeout(2500);
console.log('재는 글자:', await p.evaluate(() => document.getElementById('ver').textContent));
console.log('errors', JSON.stringify(errs.slice(0, 4))); await b.close(); })();
