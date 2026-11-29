const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(); p.on('pageerror', (e) => errs.push(e.message));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
const url = 'file:///home/user/s/running-dead/chapter/c636.html';
await p.goto(url); await p.evaluate(() => localStorage.setItem('rd_save_v1', JSON.stringify({ genes: 0, clr: { '1e': 1 }, sub: { '1e0': 1 }, up: { hp: 0, ahp: 0, atk: 0 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1 })));
await p.goto(url); await p.waitForSelector('#outg .ugb', { timeout: 30000 }); await p.waitForTimeout(300);
const rd = async (st) => { const L = []; for (const d of ['e', 'n', 'h']) { await p.evaluate((d) => { const t = document.querySelector('#outg .sh .tabs [data-d="' + d + '"]'); if (t) t.click(); }, d); await p.waitForTimeout(250);
  L.push(d + ': ' + await p.evaluate(() => { const c = [...document.querySelectorAll('#outg .sh .cd')].map((c) => c.textContent.replace(/\s+/g, ' ').trim()); return c.filter((t) => t.startsWith('클리어') || t.startsWith('보스')).join(' / ') || '(없음)'; }));
  if (st === 1 && d === 'e') { await p.evaluate(() => { const t = document.querySelector('#outg .sh'); if (t) t.scrollTop = 9999; }); await p.waitForTimeout(200); await p.screenshot({ path: __dirname + '/shots/c636_sheet.png' }); } } return L.join(' | '); };
for (const st of [1]) { await p.evaluate((st) => document.querySelector('#outg .nd[data-st="' + st + '"]').click(), st); await p.waitForTimeout(400); console.log('스테이지 ' + st + ' → ' + await rd(st)); await p.evaluate(() => { const x = document.querySelector('#outg .sh .x'); if (x) x.click(); }); await p.waitForTimeout(300); }
console.log('errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
