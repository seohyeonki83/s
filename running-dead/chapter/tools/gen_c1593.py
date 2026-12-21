import pathlib
s = pathlib.Path('c1592.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("CH_TC_L = 45 /* c1527:", "CH_TC_L = 45 + 1.5 * 3.4 /* c1593: 길 끝을 보스 몸통 1.5배만큼 늘림 */ /* c1527:")
rep("CH_TC_D0 = CH_TC_L - 1.9 - 1 * CH_TC_FAC_S", "CH_TC_D0 = CH_TC_L - 1.9 - 1 * CH_TC_FAC_S /* c1593: 늘린 길 끝 기준 = 예전 출발점에서 몸통 1.5배 뒤 */")
rep("((CH_TC_L - 1.9 - (CH_TC_B - CH_TC_FAC_S / 2)) / 360 * 1.2) * 2", "((45 - 1.9 - (CH_TC_B - CH_TC_FAC_S / 2)) / 360 * 1.2) * 2 /* c1593: 속도는 그대로 (예전 길 길이 기준) */")
pathlib.Path('c1593_patch.py').write_text('C1593_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
