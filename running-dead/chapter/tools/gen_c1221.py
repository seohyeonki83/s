import pathlib, sys
sys.path.insert(0, '.')
from c1220_patch import C1220_R
s = pathlib.Path('c1220.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1220 (빨강 · 노랑 · 주황 빼고 1% ↓) 되돌림 — c1220 바꾼 자리를 그대로 원래대로
for old, new in C1220_R: rep(new, old)
pathlib.Path('c1221_patch.py').write_text('C1221_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
