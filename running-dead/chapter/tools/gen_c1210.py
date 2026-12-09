import pathlib
s = pathlib.Path('c1209.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 테이저건: 한 발 쿨타임 28.6초 → 33초 (장탄 3발 그대로 · 백과사전 줄임은 이 위에)
rep("(k === 'taser' ? 1.1 * (CHAPTER ? 1.3 : 1) : 1)", "(k === 'taser' ? (CHAPTER ? 33 / 20 /* c1210: 한 발 33초 (전 28.6초) */ : 1.1) : 1)")
pathlib.Path('c1210_patch.py').write_text('C1210_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
