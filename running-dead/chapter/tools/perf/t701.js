// c701: 레벨업 → 무기 강화 카드 → 뒤로 → 다시 카드 3장 · 다른 카드 고르기
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html'); await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(800);
  await p.evaluate(() => window.__rd.ev(`(() => { CH_SV.seen = { citizen: 1, robot: 1, sg: 1, sniper: 1, soldier: 1, police: 1, pink: 1, drone: 1 }; tutQueue.length = 0; chGain('taser'); chGain('cash'); const P = chUpPool; chUpPool = () => ['book', 'shoes', '__w', '__w', '__w']; chLevelUp(); chUpPool = P; })()`));
  await p.waitForTimeout(500);
  const cards = () => p.evaluate(() => [...document.querySelectorAll('.cards .card')].map((c) => c.dataset.k).join(',') + ' | hd ' + (document.querySelector('.hd') || {}).textContent + ' | back ' + !!document.querySelector('.wback') + ' | ok ' + getComputedStyle(document.querySelector('.ok')).display);
  console.log('처음:', await cards());
  await p.evaluate(() => document.querySelector('.card[data-k="__w"]').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))); await p.waitForTimeout(300); console.log('무기 강화 누름:', await cards()); await p.screenshot({ path: __dirname + '/t701_a.png' });
  await press('.wback'); await p.waitForTimeout(300); console.log('뒤로:', await cards()); await p.screenshot({ path: __dirname + '/t701_b.png' });
  await p.evaluate(() => document.querySelector('.card[data-k="book"]').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))); await p.waitForTimeout(200); await press('.ok'); await p.waitForTimeout(1500);
  console.log('백과사전 고름:', await p.evaluate(() => window.__rd.ev('JSON.stringify({ book: !!owned.book, taser: lv("taser"), cash: lv("cash"), open: !!document.querySelector(".cards") })')), 'errors', JSON.stringify(errs.slice(0, 3)));
  await b.close(); })();
