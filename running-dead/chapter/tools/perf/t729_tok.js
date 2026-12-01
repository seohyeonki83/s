const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage(); await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(500);
  await p.evaluate(() => window.__rd.ev(`(() => { const d = document.createElement('div'); d.id = 'tokT'; d.style.cssText = 'position:fixed;left:0;top:0;width:390px;height:120px;z-index:9999;background:#2a2f36;display:flex;gap:14px;align-items:center;justify-content:center'; d.innerHTML = CH_ENH_K.map((k) => chEnhImg(k, 54)).join(''); document.body.appendChild(d); })()`));
  await p.waitForTimeout(200); await p.screenshot({ path: process.argv[3], clip: { x: 0, y: 0, width: 390, height: 120 } }); await b.close(); })();
