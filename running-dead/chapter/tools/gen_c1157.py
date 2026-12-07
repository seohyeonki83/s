import pathlib
s = pathlib.Path('c1156.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep(": (CHAPTER ? 5 /* c1102: 장비 5단계 */ : 10)", ": (CHAPTER ? 4 /* c1157: 장비 4단계 (끝값 그대로) · c1102: 장비 5단계 */ : 10)")
rep("passive ? lv(k) /* c1102", "passive ? lv(k) * 5 / 4 /* c1157: 4단계에 예전 5단계 수치 */ /* c1102")
rep("lv('vest') * 2 /* c1102", "lvE('vest') * 2 /* c1102")
rep("Math.min(5, lv('vest'))", "Math.min(5, lvE('vest') /* c1157 */)")
rep("(n = lv('revive')) => n >= 1 ? 3 + 1.875", "(n = lvE('revive') /* c1157 */) => n >= 1 ? 3 + 1.875")
rep("(n = lv('revive')) => n >= 1 ? Math.round", "(n = lvE('revive') /* c1157 */) => n >= 1 ? Math.round")
rep("lv('blood') > 0 ? 0.88 / 5 /* c1102", "lv('blood') > 0 ? 0.88 / 4 /* c1157: 4번 강화로 100% */ /* c1102")
rep("{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => chHalfTxt(f(n)); }", "{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => chHalfTxt(f(n * 5 / 4 /* c1157 */)); }")
rep("  for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury', 'gas']) { if (CH_STAT[k])", "  for (const k of Object.keys(CH_STAT)) if (k !== 'bag' && ITEM[k] && ITEM[k].passive) { const f = CH_STAT[k]; CH_STAT[k] = (n) => f(n * 5 / 4); }   /* c1157: 장비 4단계 — 예전 5단계 수치 */\n  for (const k of ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury', 'gas']) { if (CH_STAT[k])")
rep("typeof v === 'function' ? (n) => chHalfTxt(v(n)) : v; }", "typeof v === 'function' ? (n) => chHalfTxt(v(k === 'bag' ? n : n * 5 / 4 /* c1157 */)) : v; }")
pathlib.Path('c1157_patch.py').write_text('C1157_R = ' + repr(R) + '\n'); print('GEN_OK')
