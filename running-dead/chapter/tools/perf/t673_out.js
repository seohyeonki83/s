// c673 검증: 아웃게임 강화제 탭 — 열기 · 무기 탭 바꾸기 · 강화 찍기 (비용 10 · 11 … 차감) · 저장 · 다시 열어도 남는지
const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1 }, sub: {}, up: { hp: 10, ahp: 10, atk: 10 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, enh: { awaken: 3, mutate: 25, taser: 40, cash: 21, bomb: 150 } };
const V = process.argv[2] || 'c673', DSF = +(process.argv[3] || 1);
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: DSF }); await ctx.addInitScript((sv) => { if (!sessionStorage.getItem('x')) { sessionStorage.setItem('x', 1); localStorage.setItem('rd_save_v1', JSON.stringify(sv)); } }, SAVE);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message)); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  const sv = () => p.evaluate(() => { const o = JSON.parse(localStorage.getItem('rd_save_v1')); return { enh: o.enh, eu: o.eu }; });
  const open = async () => { await p.goto('file:///home/user/s/running-dead/chapter/' + V + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(700); };
  await open(); await p.screenshot({ path: __dirname + '/t673_o0.png' });
  console.log('아래 버튼:', await p.evaluate(() => [...document.querySelectorAll('.bt .ugb')].map((x) => x.textContent.trim() + ':' + Math.round(x.getBoundingClientRect().width)).join(' | ')));
  await p.click('[data-ehs]'); await p.waitForTimeout(400); await p.screenshot({ path: __dirname + '/t673_o1.png' });
  const info = () => p.evaluate(() => ({ have: [...document.querySelectorAll('.ehw span')].map((x) => x.dataset.h + ':' + x.textContent).join(' '), tabs: [...document.querySelectorAll('.eht button')].map((x) => x.textContent + (x.classList.contains('on') ? '*' : '') + (x.querySelector('i') ? '!' : '')).join(' '), cards: [...document.querySelectorAll('.ehc')].map((c) => c.querySelector('.n1').textContent + ' ' + c.querySelector('.lv').textContent + ' [' + [...c.querySelectorAll('.de div')].map((d) => d.textContent).join(' / ') + '] ' + (c.querySelector('.up') ? c.querySelector('.up').textContent.trim() + (c.querySelector('.up').disabled ? '(x)' : '') : 'MAX')) }));
  console.log('현금 탭:', JSON.stringify(await info()));
  await p.click('[data-eu="cash_mach"]'); await p.waitForTimeout(250); await p.screenshot({ path: __dirname + '/t673_o2.png' }); await p.waitForTimeout(1200);
  await p.click('[data-eu="cash_mach"]'); await p.waitForTimeout(1300);
  console.log('기계 유혹 2번 뒤:', JSON.stringify(await info()), JSON.stringify(await sv()));
  await p.click('[data-ehw="bomb"]'); await p.waitForTimeout(300);
  for (let i = 0; i < 12; i++) { const ok = await p.evaluate(() => { const u = document.querySelector('[data-eu="bomb_stk"]'); if (u && !u.disabled) { u.click(); return true; } return false; }); if (!ok) break; await p.waitForTimeout(120); }
  await p.waitForTimeout(1300); await p.screenshot({ path: __dirname + '/t673_o3.png' });
  console.log('끈적임 끝까지:', JSON.stringify(await info()), JSON.stringify(await sv()));
  for (const k of ['taser', 'awaken', 'mutate']) { await p.click('[data-ehw="' + k + '"]'); await p.waitForTimeout(250); console.log(k + ' 탭:', JSON.stringify((await info()).cards)); if (k !== 'taser') await p.screenshot({ path: __dirname + '/t673_o_' + k + '.png' }); }
  await open(); await p.click('[data-ehs]'); await p.waitForTimeout(300); console.log('다시 열기:', JSON.stringify((await info()).have), JSON.stringify(await sv()), 'errors', JSON.stringify(errs.slice(0, 3)));
  await b.close(); })();
