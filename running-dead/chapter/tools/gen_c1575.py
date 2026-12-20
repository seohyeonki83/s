import pathlib
s = pathlib.Path('c1574.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.tcSh = true; c.tcUp = true; c.shA = Math.atan2(me.foot.z - z, me.foot.x - x);",
    "c.hp = c.maxHp = c.maxHp * 2 / 3 /* c1575: 방패 군인 체력 3분의 2 */; c.tcSh = true; c.tcUp = true; c.shA = Math.atan2(me.foot.z - z, me.foot.x - x);")
rep("Math.pow(0.9, Math.max(0, Math.min(6, Math.floor((C.T - CH_TC_ST0 - 300) / 10)))) /* c1540",
    "Math.pow(0.9, Math.max(0, Math.min(6, Math.floor((C.T - CH_TC_ST0 - 300) / 10)))) * [0.3, 0.3, 2.4][C.pp = ((C.pp || 0) + 1) % 3] /* c1575: 세 번씩 묶어서 — 3 · 3 · 24초 비율 */ /* c1540")
pathlib.Path('c1575_patch.py').write_text('C1575_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
