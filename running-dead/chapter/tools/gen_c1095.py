import pathlib
s = pathlib.Path('c1094.mjs').read_text()
A = "  const needXp = (L) => CHAPTER ? Math.max(1, Math.round(15 + 0.023 /* c1094: 0.1 → 0.023 — 계엄(감염 790)에서 Lv35 · 첫 레벨업 5 그대로 */ * L * L - 10 * Math.exp(-L / 5))) :"
assert s.count(A) == 1
R = [(A, "  const chXp0 = (L) => Math.max(1, Math.round(15 + 0.1 * L * L - 10 * Math.exp(-L / 5)));   // 원래 곡선\n  const needXp = (L) => CHAPTER ? (L <= 8 ? chXp0(L) : Math.max(12, chXp0(8) - (L - 8))) /* c1095: Lv8까지 원래 그대로 (5 · 7 · 9 … 19) — 그 뒤로는 한 레벨마다 1씩 줄어 12까지 (뒤로 갈수록 쉬워짐) · c1094 0.023 곡선 대신 */ :")]
pathlib.Path('c1095_patch.py').write_text('C1095_R = ' + repr(R) + '\n'); print('GEN_OK')
