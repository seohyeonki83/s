import pathlib
s = pathlib.Path('c702.mjs').read_text()
a = "display:flex;align-items:center;justify-content:flex-start;gap:8px;"
assert s.count(a) == 1
# c703: 판 안 왼쪽 위 강화제 표시 — 세로로 한 줄씩 (간격 좁게)
R = [(a, "display:flex;flex-direction:column;align-items:flex-start;gap:3px;")]
pathlib.Path('c703_patch.py').write_text('C703_R = ' + repr(R) + '\n'); print(len(R))
