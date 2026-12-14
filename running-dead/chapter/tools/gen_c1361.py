import pathlib
s = pathlib.Path('c1360.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const x0 = sr.width - 6 - BW;", "const x0 = sr.width - 16 - BW; /* c1361: 오른쪽 여백 6 → 16px */")
rep("position:absolute;right:6px;top:0;width:58px;", "position:absolute;right:16px;top:0;width:58px;")
import pathlib; pathlib.Path('c1361_patch.py').write_text('C1361_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
