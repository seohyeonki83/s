import pathlib
s = pathlib.Path('c1345.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chLimCost = (k) => k === 'hyd' || k === 'arm' ? 3 : k === 'ally' ? 1 : 2;", "const chLimCost = (k) => k === 'hyd' || k === 'arm' ? 3 : 2 /* c1346: 일반 동료 5마리 1 → 2 */;")
rep("  const chLimUsed = () => Object.entries(chLimSv().s).reduce((n, [k, v]) => n + (v || 0) * chLimCost(k), 0);",
    """  const chLimUsed = () => Object.entries(chLimSv().s).reduce((n, [k, v]) => n + (v || 0) * chLimCost(k), 0);
  const chLimFit = () => { const S = chLimSv().s; let ch = false; const ord = ['ally', 'hyd', 'arm'].concat(Object.keys(S).filter((k) => !CH_LIM_W.includes(k) && !['ally', 'hyd', 'arm'].includes(k)), CH_LIM_W.slice().reverse());   /* c1346: 비용이 올라 저장된 세팅이 포인트를 넘으면 동료 → 변이 좀비 → 장비 → 무기 순으로 한 칸씩 뺀다 */
    while (chLimUsed() > chLimPts()) { const k = ord.find((q) => (S[q] || 0) > 0); if (!k) break; S[k]--; if (!S[k]) delete S[k]; ch = true; } if (ch) chSave(); };""")
rep("const LS = chLimSv(), S = LS.s; if (S.bag) { delete S.bag; chSave(); }", "const LS = chLimSv(), S = LS.s; if (S.bag) { delete S.bag; chSave(); } chLimFit();")
rep("    const LS = CH_SV.lim || (CH_SV.lim = { s: {}, best: 0 }), S = LS.s || {};\n    me.foot.set(0, 0, 0);", "    chLimFit(); const LS = CH_SV.lim || (CH_SV.lim = { s: {}, best: 0 }), S = LS.s || {};\n    me.foot.set(0, 0, 0);")
import pathlib; pathlib.Path('c1346_patch.py').write_text('C1346_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
