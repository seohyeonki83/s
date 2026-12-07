import pathlib
s = pathlib.Path('c1107.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
W = ['taser', 'cash', 'bomb', 'mutate', 'awaken', 'fury', 'gas']
# 1. 한도 10 → 8
rep("  const chWpnMax = () => 10;", "  const chWpnMax = () => 8;   /* c1108: 판 안 무기 8단계 (흰 ★4 · 빨간 ★4) — 효과는 lvW로 예전 10단계에 맞춘다 */")
# 2. 효과 단계
rep("  const lv = (k) => CHAPTER ? (ilv[k] || 0) : up.brain;", "  const lv = (k) => CHAPTER ? (ilv[k] || 0) : up.brain;\n  const lvW = (k) => CHAPTER ? lv(k) * 10 / 8 : lv(k);   /* c1108: 무기 효과 단계 — 8단계를 예전 10단계 수치로 (끝값 그대로) */")
# 3. 효과 자리
rep("const chLureT = () => 3 + 0.3 * Math.min(10, CHAPTER ? lv('cash') : 0)", "const chLureT = () => 3 + 0.3 * Math.min(10, CHAPTER ? lvW('cash') : 0)")
rep("const cashK = () => CHAPTER ? chCashR(lv('cash')) / SIGHT", "const cashK = () => CHAPTER ? chCashR(lvW('cash')) / SIGHT")
rep("const tzN = CHAPTER ? 1 + 0.5 * Math.min(10, lv('taser'))", "const tzN = CHAPTER ? 1 + 0.5 * Math.round(Math.min(10, lvW('taser'))) /* c1108 */")
rep("const MUT_T = () => CHAPTER ? chMutT10(lv('mutate'))", "const MUT_T = () => CHAPTER ? chMutT10(lvW('mutate'))")
rep("(CHAPTER ? 1 - 0.02 * Math.min(10, lv('bomb')) : 1)", "(CHAPTER ? 1 - 0.02 * Math.min(10, lvW('bomb')) : 1)")
rep("(CHAPTER ? 0.3 /* c1061: 2칸 · 10단계 5칸 */ * Math.min(10, lv('bomb'))", "(CHAPTER ? 0.3 /* c1061: 2칸 · 10단계 5칸 */ * Math.min(10, lvW('bomb'))")
rep("const chFuryK = (n = lv('fury')) =>", "const chFuryK = (n = lvW('fury')) =>")
rep("const chGasDur = (n = lv('gas')) =>", "const chGasDur = (n = lvW('gas')) =>")
rep("const chAccMax = () => CHAPTER ? chMutT10(lv('awaken'))", "const chAccMax = () => CHAPTER ? chMutT10(lvW('awaken'))")
# 4. 테이저 명수 글 — 0.5명 단위
rep("const chTzNm = (n) => { const v = 1 + 0.5 * n;", "const chTzNm = (n) => { const v = 1 + 0.5 * Math.round(n);   /* c1108 */")
# 5. 설명 · 짧은 수치 — 8단계 → 10단계 값
rep("CH_STAT[k] = (n) => f(Math.min(10, n)); } if (CH_SHORT[k]) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(Math.min(10, n)); } }",
    "CH_STAT[k] = (n) => f(Math.min(10, n * 10 / 8)); } if (CH_SHORT[k]) { const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(Math.min(10, n * 10 / 8)); } }   /* c1108: 8단계 */")
L = [l for l in s.split('\n') if l.startswith("    for (const k of Object.keys(T)) { const [c, g, d, v] = T[k];")]
assert len(L) == 1
R.append((L[0], L[0] + "\n    for (const k of " + repr(W).replace("'", "'") + ") { const f = CH_STAT[k]; if (typeof f === 'function') CH_STAT[k] = (n) => f(Math.min(10, n * 10 / 8)); }   /* c1108: 무기 설명 — 8단계를 10단계 값으로 */"))
rep("CHAPTER && n > 5 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 5)}</span>` : chStars(n);", "CHAPTER && n > 4 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 4)}</span>` /* c1108: 무기 흰 ★4 다음 빨간 ★4 */ : chStars(n);")
rep("(n) => `${chEuF(1 + 0.5 * Math.min(10, n))}명 감전`", "(n) => `${chEuF(1 + 0.5 * Math.round(Math.min(10, n)))}명 감전` /* c1108: 효과와 같이 0.5명 단위 */")
pathlib.Path('c1108_patch.py').write_text('C1108_R = ' + repr(R) + '\n'); print('GEN_OK')
