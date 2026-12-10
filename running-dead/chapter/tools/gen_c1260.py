import pathlib
s = pathlib.Path('c1259.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("  const chLvSp = (L) => L % 9 === 0;", "  const chLvSp = (L) => L % 9 === 0 || L === 30 || L === 60;   /* c1260: 30 (고급 장비) · 60 (전설 장비)도 스페셜 */")
rep("  const chLvRw = (L) => { const c = Math.min(6",
    """  const chLvRw = (L) => { if (L <= 60) return chLvRw60(L); return chLvRwOld(L); };
  const chLvRw60 = (L) => {   /* c1260: 60레벨까지 표 — 유전자는 그 레벨 한 번 값(50 + 레벨) × 3번, 강화제 · 보석은 레벨마다 1%씩 더 (60레벨 1.6배) */
    const k = 1 + L / 100, e = Math.round(20 * k / 5) * 5, g = Math.round(3 * (CH_UP_COST + L) / 10) * 10, gm = (n) => Math.round(n * k);
    const T = { 3: { enh: e }, 6: { genes: g }, 9: { gem: gm(10), enh: 2 * e }, 12: { card: [0, 3] }, 15: { enh: e }, 18: { gem: gm(10), card: [0, 5] }, 21: { genes: g }, 24: { card: [0, 3] }, 27: { gem: gm(20), enh: 3 * e },
      30: { card: [1, 1] } /* 고급 장비 */, 33: { genes: g }, 36: { gem: gm(10), enh: 2 * e }, 39: { card: [0, 3] }, 42: { enh: e }, 45: { gem: gm(10), card: [0, 5] }, 48: { genes: g }, 51: { card: [0, 3] }, 54: { gem: gm(20), enh: 3 * e }, 57: { genes: g },
      60: { card: [2, 1] } /* 전설 장비 */ };
    return T[L] || { enh: e }; };
  const chLvRwOld = (L) => { const c = Math.min(6""")
pathlib.Path('c1260_patch.py').write_text('C1260_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
