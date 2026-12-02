const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const ev = (c) => p.evaluate((c) => { try { const r = window.__rd.ev(c); return typeof r === 'string' ? r : JSON.stringify(r); } catch (e) { return 'THROW ' + e.message; } }, c);
  // 모든 사람을 '보이는 것'으로 만들어 보정을 끝까지 돌린다
  await ev(`(() => { iSee = () => true; return 1; })()`);
  await p.waitForTimeout(3000);
  console.log(await ev(`JSON.stringify({ 빨강: chDiscR, 경찰: chDiscP, 주황: chDiscO, 최대: [CH_DISC_N, CH_DISC_P, CH_DISC_O], 확률: CH_DISC_PR, 바뀐노랑체력: [...new Set(bodies.filter((b) => b.kind === "citizen" && b.guard && b.demoted).map((b) => +b.maxHp.toFixed(1)))], 보통노랑: chYHPof(), 본사람: bodies.filter((b) => b.disc).length })`), errs.slice(0, 2));
  await b.close(); })();
