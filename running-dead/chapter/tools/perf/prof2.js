// node perf/prof2.js <variant> <seconds>  — 그냥 가만히 서서 seconds초를 돌리며 함수별 시간 (크롬 프로파일러)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(() => { window.__seed = 145421; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.route('**/three.module.min.js', (r) => r.fulfill({ path: __dirname + '/../../node_modules/three/build/three.module.min.js', contentType: 'application/javascript' }));
  await p.goto('file://' + __dirname + '/../var/' + process.argv[2] + '.html');
  await p.waitForFunction(() => window.__rdReady && window.__rd && window.__rd.me, null, { timeout: 120000 }); await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelectorAll('.okBtn, #ldx .go').forEach((x) => x.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true })))); await p.waitForTimeout(500);
  const cdp = await ctx.newCDPSession(p); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 1000 }); await cdp.send('Profiler.start');
  const r = await p.evaluate((S) => window.__rd.ev(`(() => { const t0 = performance.now(); const log = []; for (let s = 0; s < ${S}; s++) { const t1 = performance.now(); for (let i = 0; i < 60; i++) stepWorld(1 / 60); log.push(Math.round(performance.now() - t1)); } return log.join(','); })()`), +process.argv[3] || 10);
  const { profile } = await cdp.send('Profiler.stop'); console.log(r);
  const self = new Map(), dt = profile.timeDeltas, byId = new Map(profile.nodes.map((n) => [n.id, n]));
  profile.samples.forEach((id, i) => { const n = byId.get(id), k = n.callFrame.functionName + ':' + n.callFrame.lineNumber; self.set(k, (self.get(k) || 0) + dt[i]); });
  console.log([...self.entries()].sort((a, b) => b[1] - a[1]).slice(0, 14).map(([k, v]) => k + ' ' + Math.round(v / 1000) + 'ms').join('\n'));
  { const par = new Map(); for (const n of profile.nodes) for (const c of (n.children || [])) par.set(c, n.id); const tot = new Map(); profile.samples.forEach((id, i) => { const n = byId.get(id); if (n.callFrame.functionName !== 'bufferSubData') return; const ch = []; let q = id; for (let d = 0; d < 9 && q !== undefined; d++) { const m = byId.get(q); ch.push(m.callFrame.functionName + ':' + m.callFrame.lineNumber); q = par.get(q); } const k = ch.join(' < '); tot.set(k, (tot.get(k) || 0) + dt[i]); }); console.log('--- bufferSubData callers'); console.log([...tot.entries()].sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, v]) => Math.round(v / 1000) + 'ms ' + k).join('\n')); }
  if (errs.length) console.log('ERR', errs.slice(0, 3)); await b.close(); })();
