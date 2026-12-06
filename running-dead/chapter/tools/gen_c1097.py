import pathlib
s = pathlib.Path('c1096.mjs').read_text()
A = "  const needXp = (L) => CHAPTER ? (L <= 8 ? chXp0(L) : Math.max(15, Math.round(chXp0(8) - 0.5 * (L - 8)))) /* c1096: 그 뒤로 두 레벨마다 1씩 줄어 15까지 · 팬데믹(330)에서 원래보다 +6 */"
assert s.count(A) == 1
R = [(A, "  const needXp = (L) => CHAPTER ? (L <= 6 ? chXp0(L) : Math.max(12, chXp0(6) - 2 * (L - 6))) /* c1097: Lv6까지 원래 그대로 (5 · 7 · 9 · 10 · 12 · 14 · 16) — 그 뒤 14 → 12 고정 · 비상(160) Lv14 (원래 11) · 총동원령(540) Lv45 */")]
pathlib.Path('c1097_patch.py').write_text('C1097_R = ' + repr(R) + '\n'); print('GEN_OK')
