const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader'] });
  for (const [nm, up, tr, enh] of [['포인트 5 (모자람)', { hp: 50, ahp: 0, atk: 0 }, {}, {}], ['포인트 10', { hp: 100, ahp: 0, atk: 0 }, {}, {}], ['강화제 9개', { hp: 0, ahp: 0, atk: 0 }, {}, { cash: 9 }], ['강화제 10개', { hp: 0, ahp: 0, atk: 0 }, {}, { cash: 10 }]]) {
    const SAVE = { genes: 5, clr: {}, sub: {}, up, tr, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, enh };
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript((sv) => { localStorage.setItem('rd_save_v1', JSON.stringify(sv)); }, SAVE);
    const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
    await p.goto('file:///home/user/s/running-dead/chapter/' + process.argv[2] + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(300);
    console.log(nm, await p.evaluate(() => ({ tp: document.querySelector('.top .tpn').textContent, trDot: !!document.querySelector('[data-trs] .bd2'), ehDot: !!document.querySelector('[data-ehs] .bd2') }))); await ctx.close(); }
  await b.close(); })();
