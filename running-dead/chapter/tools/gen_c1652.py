import pathlib
s = pathlib.Path('c1651.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1652: 타입 C 처음 단계 출동 — 반반 훈련병 3 / 훈련병 2 + 훈련 로봇 1 ──
rep("(Math.random() < 0.5 ? ['tr', 'tr'] : ['tr', 'trbot'])", "(Math.random() < 0.5 ? ['tr', 'tr', 'tr'] : ['tr', 'tr', 'trbot']) /* c1652: 하나씩 더 */")
pathlib.Path('c1652_patch.py').write_text('C1652_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
