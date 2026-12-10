import pathlib
from c1233_patch import C1233_R
s = pathlib.Path('c1233.mjs').read_text()
R = []
# c1233 (빨강 · 노랑 · 주황 · 경찰 빼고 1% ↓) 되돌리기 — 코드는 c1232 와 같다
for old, new in reversed(C1233_R):
    assert s.count(new) == 1, new[:90]
    s = s.replace(new, old); R.append((new, old))
pathlib.Path('c1234_patch.py').write_text('C1234_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
