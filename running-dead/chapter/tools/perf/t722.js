const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] }); const errs = [];
const p = await (await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 })).newPage(); p.on('pageerror', (e) => errs.push(e.message));
await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
const url = 'file:///home/user/s/running-dead/chapter/c618.html';
await p.goto(url); await p.evaluate(() => localStorage.setItem('rd_save_v1', JSON.stringify({ genes: 1000, clr: { '1e': 1 }, sub: {}, up: { hp: 7, ahp: 0, atk: 0 }, tr: { leech: 4 }, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1 })));
await p.goto(url); await p.waitForSelector('#outg .ugb', { timeout: 30000 }); await p.waitForTimeout(300);
const sv = () => p.evaluate(() => JSON.parse(localStorage.getItem('rd_save_v1')));
await p.evaluate(() => [...document.querySelectorAll('#outg .ugb')].find((x) => x.textContent.includes('성장')).click()); await p.waitForTimeout(400);
const L = [];
for (const k of ['ahp', 'ahp', 'ahp', 'ahp', 'ahp', 'hp']) { await p.evaluate((k) => { const x = document.querySelector('[data-up="' + k + '"]'); if (x) x.click(); }, k); await p.waitForTimeout(1200); const s = await sv(); L.push(k + '→ up ' + JSON.stringify(s.up) + ' 유전자 ' + s.genes); }
console.log(L.join('\n'));
console.log('안내 글:', await p.evaluate(() => (document.querySelector('.gh') || {}).textContent));
await p.screenshot({ path: __dirname + '/shots/c618_grow.png' });
await p.evaluate(() => { const x = document.querySelector('.sh .x'); if (x) x.click(); }); await p.waitForTimeout(400);
await p.evaluate(() => document.querySelector('#outg .ugb[data-trs]').click()); await p.waitForTimeout(500);
console.log('특성 목록:', await p.evaluate(() => [...document.querySelectorAll('[data-tr]')].map((x) => x.textContent.replace(/\s+/g, ' ').trim()).join(' | ')));
await p.screenshot({ path: __dirname + '/shots/c618_traits.png' });
console.log('errors', JSON.stringify(errs.slice(0, 3))); await b.close(); })();
