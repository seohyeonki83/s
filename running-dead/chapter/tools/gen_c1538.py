import pathlib
s = pathlib.Path('c1537.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 1. 훈련병 체력 3분의 1 더 줄임 (경찰의 80% → 그 2/3)
rep("c.hp = c.maxHp = c.maxHp * 0.8; c.sight", "c.hp = c.maxHp = c.maxHp * 0.8 * 2 / 3 /* c1538: 체력 3분의 1 더 줄임 */; c.sight")

pathlib.Path('c1538_patch.py').write_text('C1538_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
