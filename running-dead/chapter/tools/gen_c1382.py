import pathlib
s = pathlib.Path('c1381.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("""k === 'ally' ? 1 + Math.floor(n / 2) : 2;""", """k === 'ally' ? 1 + n /* c1382: 일반 동료 한 칸마다 +1 (1 · 2 · 3 · 4 …) · 전: 2칸마다 +1 */ : 2;""")
import pathlib; pathlib.Path('c1382_patch.py').write_text('C1382_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
