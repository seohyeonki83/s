const { chromium } = require('playwright');
const SAVE = { genes: 5, clr: { '1e': 1 }, sub: {}, up: { hp: 10, ahp: 10, atk: 10 }, tr: {}, seen: {}, tut: true, mig: 1, v2: 1, v3: 1, v4: 1, v5: 1, u2: 1, u3: 1, t655: 1, t668: 1, t670: 1, enh: { awaken: 3, mutate: 25, taser: 40, cash: 21, bomb: 150 } };
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader'] });
  for (const [w, h] of [[390, 844], [375, 667], [320, 568]]) { const ctx = await b.newContext({ viewport: { width: w, height: h } }); await ctx.addInitScript((sv) => { localStorage.setItem('rd_save_v1', JSON.stringify(sv)); }, SAVE);
    const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
    await p.goto('file:///home/user/s/running-dead/chapter/' + process.argv[2] + '.html'); await p.waitForSelector('[data-ehs]', { timeout: 90000 }); await p.waitForTimeout(400); await p.click('[data-ehs]'); await p.waitForTimeout(300);
    for (const k of ['cash', 'mutate']) { await p.click('[data-ehw="' + k + '"]'); await p.waitForTimeout(200);
      console.log(w + 'x' + h, k, JSON.stringify(await p.evaluate(() => { const r = (q) => { const e = document.querySelector(q); const b = e.getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom)]; }; const cs = [...document.querySelectorAll('.ehc.e2')].map((c) => c.scrollHeight - c.clientHeight); return { card: r('.ehc.e2'), tabs: r('.eh2 .eht'), nav: r('#outg .bt'), over: cs }; }))); }
    await p.screenshot({ path: __dirname + '/t695_' + h + '.png' }); await ctx.close(); }
  await b.close(); })();
