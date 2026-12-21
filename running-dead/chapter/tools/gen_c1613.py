import pathlib
s = pathlib.Path('c1612.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("(CH_TYPEC ? 0 /* c1534: 타입 C는 아직 쉬움 수치만 */ : CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0)",
    "(CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0) /* c1613: 타입 C도 난이도 보정 (c1534 쉬움 고정 풀기) */")
pathlib.Path('c1613_patch.py').write_text('C1613_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
