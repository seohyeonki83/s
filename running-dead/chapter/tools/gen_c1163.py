import pathlib
s = pathlib.Path('c1162.mjs').read_text()
a = "    if (s.d < CASH_GET) {                    // v237"
assert s.count(a) == 1
R = [(a, "    if (s.d < (CHAPTER ? 0.1 /* c1163: 현금 한가운데까지 — 완전히 뭉친다 */ : CASH_GET)) {                    // v237")]
pathlib.Path('c1163_patch.py').write_text('C1163_R = ' + repr(R) + '\n'); print('GEN_OK')
