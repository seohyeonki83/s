import pathlib
s = pathlib.Path('c1106.mjs').read_text()
A = "  const chSfAt = (n) => 80 + (n - 1) * 100;"
assert s.count(A) == 1
R = [(A, "  const chSfAt = (n) => 80 + (n - 1) * 100 - (CH_RUN && n > 1 && n === chBossN() ? (CH_DIF === 'e' ? 10 : 20) : 0);   /* c1107: 마지막 특공대 → 보스 간격 — 쉬움 100 → 90초 (10%) · 보통 · 어려움 100 → 80초 (20%) */")]
pathlib.Path('c1107_patch.py').write_text('C1107_R = ' + repr(R) + '\n'); print('GEN_OK')
