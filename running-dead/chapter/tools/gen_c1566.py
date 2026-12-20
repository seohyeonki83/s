import pathlib
s = pathlib.Path('c1565.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("k === 1 ? ['tr', 'robot'] : ['soldier', 'robot']", "k === 1 ? ['tr', 'robot'] : Math.random() < 0.5 ? ['soldier', 'robot'] : ['soldier', 'trbot'] /* c1566: 2단계 반반 */")
pathlib.Path('c1566_patch.py').write_text('C1566_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
