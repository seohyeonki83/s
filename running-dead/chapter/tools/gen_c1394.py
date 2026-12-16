import pathlib
s = pathlib.Path('c1393.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("add(Math.round(W * 0.5), ''); add(Math.round(Y * 0.5), 'guard');", "add(Math.round(W * (1.5 * 1.3 - 1)), ''); add(Math.round(Y * (1.5 * 1.2 - 1)), 'guard');   /* c1394: 지금보다 하양 30% · 노랑 20% 더 (원래의 1.95배 · 1.8배) */")
import pathlib; pathlib.Path('c1394_patch.py').write_text('C1394_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
