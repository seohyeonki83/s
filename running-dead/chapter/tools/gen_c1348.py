import pathlib
s = pathlib.Path('c1347.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("k === 'hyd' || k === 'arm' ? 3 + n : k === 'ally' ? 1 + n : 2;", "k === 'hyd' || k === 'arm' ? 3 + Math.floor(n / 2) : k === 'ally' ? 1 + Math.floor(n / 2) : 2;   /* c1348: 2칸마다 +1 — 히드라 · 덩치 3 · 3 · 4 · 4 · 5 … · 동료 1 · 1 · 2 · 2 · 3 … */")
import pathlib; pathlib.Path('c1348_patch.py').write_text('C1348_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
