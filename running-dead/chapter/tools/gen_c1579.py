import pathlib
s = pathlib.Path('c1578.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("Math.random() < 0.5 ? ['soldier', 'robot', 'tr', 'tr'] : ['soldier', 'tr', 'tr', 'trbot'] /* c1578",
    "Math.random() < 0.5 ? ['soldier', 'tr', 'tr', 'trbot'] : ['robot', 'tr', 'tr', 'trbot'] /* c1579: 반반 군인 / 군사 로봇 + 훈련병 2 + 훈련 로봇 */ /* c1578")
pathlib.Path('c1579_patch.py').write_text('C1579_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
