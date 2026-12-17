import pathlib
s = pathlib.Path('c1410.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("for (const type of ['soldier', ex[k++]])", "for (const type of [Math.random() < 0.5 ? 'soldier' : 'robot'] /* c1411: 바리케이드마다 1명 — 군인 또는 군사 로봇 (반반) */)")
import pathlib; pathlib.Path('c1411_patch.py').write_text('C1411_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
