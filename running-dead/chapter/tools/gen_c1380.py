import pathlib
s = pathlib.Path('c1379.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("+ 0.02 /* c1375: 기본 +2 (1챕터 쉬움 104 · 한계 도전 웨이브 1 = 89)", "+ 0.04 /* c1380: 기본 +2 더 (1챕터 쉬움 106 · 한계 도전 웨이브 1 = 91) · c1375: 기본 +2 (104 · 89)")
import pathlib; pathlib.Path('c1380_patch.py').write_text('C1380_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
