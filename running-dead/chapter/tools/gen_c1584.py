import pathlib
s = pathlib.Path('c1583.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("Math.random() < 0.5 ? ['tr', 'tr', 'trbot'] : ['soldier', 'tr', 'tr'] /* c1582",
    "Math.random() < 0.5 ? ['tr', 'tr', 'trbot'] : ['soldier'] /* c1584: 반반 훈련병 2 + 훈련 로봇 / 군인 1 */ /* c1582")
rep("if (M.tcW === undefined) M.tcW = C.fac.indexOf(M) * 10;", "if (M.tcW === undefined) M.tcW = C.fac.indexOf(M) * 7.5 /* c1584: 7.5초 터울 */;")
pathlib.Path('c1584_patch.py').write_text('C1584_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
