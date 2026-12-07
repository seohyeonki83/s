import pathlib
s = pathlib.Path('c1124.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("function chRiotAdd() { try {", "function chRiotAdd() { return 0; /* c1125: 진압 로봇 섞임 추가 없앰 (경찰 증원은 그대로) */ try {")
rep("else if (a.vig || a.guard || a.attacker) dmg *= 1.1;   /* c1123: 빨강 · 노랑 · 주황 10% ↑ */",
    "else if (a.vig || a.guard || a.attacker) dmg *= 1.1 * 1.12;   /* c1123: 빨강 · 노랑 · 주황 10% ↑ · c1125: 12% 더 */")
pathlib.Path('c1125_patch.py').write_text('C1125_R = ' + repr(R) + '\n'); print('GEN_OK')
