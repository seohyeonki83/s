import pathlib
s = pathlib.Path('c1275.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 변이 · 각성 시간: 원래대로 (처음 5초 → 8단계 28초, 고르게)
rep("const chMutT10 = (n) => 5 + 23 * Math.max(0, Math.min(1, (0.8 * n - 1) / 7));   /* c1267: 판 안 1단계 5초 · 8단계 28초 */", "const chMutT10 = (n) => 5 + 2.3 * Math.max(0, Math.min(10, n));   /* c1276: 처음 5초 → 8단계 28초 (c1267 되돌림) */")
# 장비: 4단계 안에 예전 5단계 압축 (효과 단계 = 단계 × 5/4)
rep("ITEM[k].passive ? lv(k) /* c1102", "ITEM[k].passive ? lv(k) * 5 / 4 /* c1276: 4단계에 예전 5단계 압축 */ /* c1102")
rep("lv('vest') * 2 /* c1102", "lvE('vest') * 2 /* c1276 */ /* c1102")
rep("const chReviveInv = (n = lv('revive'))", "const chReviveInv = (n = lvE('revive') /* c1276 */)")
rep("const chReviveN = (n = lv('revive'))", "const chReviveN = (n = lvE('revive') /* c1276 */)")
rep("0.88 / 5 /* c1102: 5번 강화로 100% */", "0.88 / 4 /* c1276: 4번 강화로 100% */ /* c1102: 5번 강화로 100% */")
rep("  for (const k of Object.keys(CH_STAT)) if (k !== 'bag' && ITEM[k] && ITEM[k].passive) { const f = CH_STAT[k]; CH_STAT[k] = (n) => chHalfTxt(f(n)); }",
    "  for (const k of Object.keys(CH_STAT)) if (k !== 'bag' && ITEM[k] && ITEM[k].passive) { const f = CH_STAT[k]; CH_STAT[k] = (n) => chHalfTxt(f(CHAPTER ? n * 5 / 4 /* c1276 */ : n)); }")
rep("const S = CH_SHORT[k], f = S[1]; S[1] = (n) => chHalfTxt(f(n)); }", "const S = CH_SHORT[k], f = S[1]; S[1] = (n) => chHalfTxt(f(CHAPTER ? n * 5 / 4 /* c1276 */ : n)); }")
rep("typeof v === 'function' ? (n) => chHalfTxt(v(n)) : v; }   /* c791 */", "typeof v === 'function' ? (n) => chHalfTxt(v(CHAPTER && k !== 'bag' ? n * 5 / 4 /* c1276 */ : n)) : v; }   /* c791 */")
# 돌진 피해 1/3 ↓
rep("(tkD ? (0.5 + Math.max(0, car.tkM)) * 0.9 * 0.85 * 0.98 : 1)", "(tkD ? (0.5 + Math.max(0, car.tkM)) * 0.9 * 0.85 * 0.98 * 2 / 3 /* c1276: 돌진 1/3 ↓ */ : 1)")
pathlib.Path('c1276_patch.py').write_text('C1276_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
