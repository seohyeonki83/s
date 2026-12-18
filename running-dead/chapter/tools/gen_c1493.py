import pathlib
s = pathlib.Path('c1492.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 한계 도전 1 '-N' — '다음 웨이브' 글자보다 위에서 (안 겹치게)
rep("'px;top:' + Math.round(r.top - sr.top - 30) + 'px;font:900 22.8px/1 system-ui;",
    "'px;bottom:' + Math.round(sr.bottom - ((chLimB.firstChild && chLimB.firstChild.getBoundingClientRect().top) || r.top - 30) + 6) + 'px;font:900 22.8px/1 system-ui;")
pathlib.Path('c1493_patch.py').write_text('C1493_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
