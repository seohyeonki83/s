import pathlib
s = pathlib.Path('c1154.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("const T = ARMOR_KT * r / 10 * 1.2, D = SNIPER_KD * r / 10 * 1.2 /* c1149: 적 공격 넉백 시간 · 거리 20% ↑ */",
    "const T = ARMOR_KT * r / 10 * 1.2 * 1.25, D = SNIPER_KD * r / 10 * 1.2 * 1.25 /* c1149: 적 공격 넉백 시간 · 거리 20% ↑ · c1155: 25% 더 */")
rep("chKnK = 1.2; const ok", "chKnK = 1.2 * 1.25 /* c1155 */; const ok")
pathlib.Path('c1155_patch.py').write_text('C1155_R = ' + repr(R) + '\n'); print('GEN_OK')
