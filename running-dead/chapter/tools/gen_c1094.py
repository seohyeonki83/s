import pathlib
s = pathlib.Path('c1093.mjs').read_text()
A = "  const needXp = (L) => CHAPTER ? Math.max(1, Math.round(15 + 0.1 * L * L - 10 * Math.exp(-L / 5))) :"
assert s.count(A) == 1
R = [(A, "  const needXp = (L) => CHAPTER ? Math.max(1, Math.round(15 + 0.023 /* c1094: 0.1 → 0.023 — 계엄(감염 790)에서 Lv35 · 첫 레벨업 5 그대로 */ * L * L - 10 * Math.exp(-L / 5))) :")]
pathlib.Path('c1094_patch.py').write_text('C1094_R = ' + repr(R) + '\n'); print('GEN_OK')
