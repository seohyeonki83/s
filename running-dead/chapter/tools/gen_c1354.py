import pathlib
s = pathlib.Path('c1353.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_CIV = 27 /* c1351: 20 → 27 (3분의 1 더) · c1339: 30 → 20 */, CH_LIM_CIVT = 3.75 /* c1351: 다시 채우는 것도 3분의 1 더 — 5초에 한 명 → 3.75초에 한 명 */,",
    "CH_LIM_CIV = 12 /* c1354: 하양 5 + 노랑 7 (전 27명 반반 13.5 → 하양 1/3 · 노랑 1/2) */, CH_LIM_CIVN = { '': 5, guard: 7 }, CH_LIM_CIVT = 8.4 /* c1354: 다시 채우기도 같은 비율 (3.75초 × 27/12) */,")
rep("for (let i = 0; i < CH_LIM_CIV; i++) chLimCiv(4); chLimSpawn(", "for (const t in CH_LIM_CIVN) for (let i = 0; i < CH_LIM_CIVN[t]; i++) chLimCiv(4, t); chLimSpawn(")
rep("  function chLimCiv(dMe) {   // c1326: 하양 · 노랑 한 명", "  function chLimCiv(dMe, ty) {   // c1354: ty = '' 하양 · 'guard' 노랑 (없으면 모자란 쪽) · c1326: 하양 · 노랑 한 명")
rep("      if (r < dMe || !freeSpot(x, z, null)) continue;\n      chExact = true; const c = chPut(x, z, chRoamArea(x, z), Math.random() < 0.5 ? '' : 'guard'); chExact = false; chLim.civ.push(c); return c; }",
    "      if (r < dMe || !freeSpot(x, z, null)) continue;\n      if (ty === undefined) { const n = (t) => chLim.civ.filter((q) => q.limCv === t).length; ty = n('') / CH_LIM_CIVN[''] <= n('guard') / CH_LIM_CIVN.guard ? '' : 'guard'; }\n      chExact = true; const c = chPut(x, z, chRoamArea(x, z), ty); chExact = false; c.limCv = ty; chLim.civ.push(c); return c; }")
rep("> 40) { chBTgone(c); chLimCiv(12); }", "> 40) { chBTgone(c); chLimCiv(12, c.limCv); }")
import pathlib; pathlib.Path('c1354_patch.py').write_text('C1354_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
