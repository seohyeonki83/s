import pathlib
s = pathlib.Path('c1263.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chEuCost = (lv) => 10 + 4 * lv;   /* c1263: 단계마다 +4 (10 · 14 · … · 46) */", "const chEuCost = (lv) => 10 + 5 * lv;   /* c1264: 단계마다 +5 (10 · 15 · … · 55) */")
rep("  if (!CH_SV.e1263) {", "  if (!CH_SV.e1264) {   /* c1264: +5 로 — c1263 정리를 거친 세이브는 +4 로 쓴 것, 아니면 +2 로 쓴 것 */")
rep("    const old = (lv) => 10 + 2 * lv;", "    const ok = !!CH_SV.e1263, old = (lv) => 10 + (ok ? 4 : 2) * lv;")
rep("    CH_SV.e1263 = 1; chSave(); }", "    CH_SV.e1263 = CH_SV.e1264 = 1; chSave(); }")
pathlib.Path('c1264_patch.py').write_text('C1264_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
