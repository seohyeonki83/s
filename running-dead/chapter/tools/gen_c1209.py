import pathlib
s = pathlib.Path('c1208.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 현금 · 부패가스: 처음 쿨타임 42.9초 → 40초 (백과사전 · 그 밖의 줄임은 이 위에 그대로)
rep("(CHAPTER && (k === 'cash' || k === 'gas') ? 0.88 : 1) /* c1164: 현금 · 부패가스 쿨타임 12% ↓ */",
    "(CHAPTER && (k === 'cash' || k === 'gas') ? 40 / (37.5 * 1.3) : 1) /* c1209: 현금 · 부패가스 처음 쿨타임 40초 (전 42.9초) */ /* c1164: 현금 · 부패가스 쿨타임 12% ↓ */")
pathlib.Path('c1209_patch.py').write_text('C1209_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
