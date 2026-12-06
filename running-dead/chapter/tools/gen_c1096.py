import pathlib
s = pathlib.Path('c1095.mjs').read_text()
A = "  const needXp = (L) => CHAPTER ? (L <= 8 ? chXp0(L) : Math.max(12, chXp0(8) - (L - 8)))"
assert s.count(A) == 1
R = [(A, "  const needXp = (L) => CHAPTER ? (L <= 8 ? chXp0(L) : Math.max(15, Math.round(chXp0(8) - 0.5 * (L - 8)))) /* c1096: 그 뒤로 두 레벨마다 1씩 줄어 15까지 · 팬데믹(330)에서 원래보다 +6 */")]
pathlib.Path('c1096_patch.py').write_text('C1096_R = ' + repr(R) + '\n'); print('GEN_OK')
