// c673 끝에서 끝까지: 아웃게임 → 강화 하나 찍기 → 스테이지 1 쉬움 시작 → 침투하기 → 몇 초 돌려 오류가 없는지
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: {}, sub: {}, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, v6: 1, gem: 0, wp: { taser: [0, 0, 0, 0, 1], cash: [0, 0, 0, 0, 1], bomb: [0, 0, 0, 0, 1], mutate: [0, 0, 0, 0, 1], awaken: [0, 0, 0, 0, 1] }, enh: { awaken: 30, mutate: 30, taser: 30, cash: 30, bomb: 30 } };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message + ' ' + (e.stack || '').split('\n').slice(0, 2).join(' | '))); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file:///home/user/s/running-dead/chapter/' + (process.argv[2] || 'c673') + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(500);
  await p.click('[data-ehs]'); await p.waitForTimeout(300); for (const [w, u] of [['taser', 'taser_dur'], ['bomb', 'bomb_dur'], ['mutate', 'mutate_spl'], ['awaken', 'awaken_eva'], ['cash', 'cash_mach']]) { await p.click('[data-ehw="' + w + '"]'); await p.waitForTimeout(150); await p.click('.ehc[data-u="' + u + '"]'); await p.waitForTimeout(100); await p.click('.up1'); await p.waitForTimeout(150); }
  await p.click('[data-ehs]'); await p.waitForTimeout(200);
  await p.click('.cb[data-cb="1e"]'); await p.waitForTimeout(400); await p.click('.gof .go'); 
  await p.waitForSelector('#ldx .go', { timeout: 120000 }); await p.waitForTimeout(300);
  const press = (sel) => p.evaluate((s) => document.querySelectorAll(s).forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }))), sel);
  await press('#ldx .go'); await p.waitForTimeout(1500); await press('.okBtn'); await p.waitForTimeout(1200); await press('.okBtn'); await p.waitForTimeout(4000);
  const st = await p.evaluate(() => ({ mis: !!document.getElementById('chmis'), outg: !!document.getElementById('outg'), eu: JSON.parse(localStorage.getItem('rd_save_v1')).eu, enh: JSON.parse(localStorage.getItem('rd_save_v1')).enh, hud: document.getElementById('gene') ? document.getElementById('gene').textContent : null }));
  await p.screenshot({ path: __dirname + '/t673_e2e.png' });
  console.log(JSON.stringify(st), 'errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
