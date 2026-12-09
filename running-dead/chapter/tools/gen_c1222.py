import pathlib, sys
sys.path.insert(0, '.')
from c1220_patch import C1220_R
s = pathlib.Path('c1221.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 빨강 · 노랑 · 주황 빼고 적 1% ↓ (체력 · 공격) — 경찰 · 진압 로봇 · 군인 · 저격수 · 사각 로봇 · 터렛 · 드론 · 보스 (c1220 과 같은 변경)
for old, new in C1220_R: rep(old, new.replace('c1220', 'c1222'))
pathlib.Path('c1222_patch.py').write_text('C1222_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
