import pathlib
s = pathlib.Path('c1650.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1651: 건잭 HP 3700 → 3200 · 박격포 HP 4500 → 4100 · 박격포 공격 속도 25% 빠르게 (6 → 4.8초마다) ──
rep("* 3700 / 5000 /* c1628: 건잭 HP 3700 (스테이지 1 쉬움) */", "* 3200 / 5000 /* c1651: 건잭 HP 3200 (첫 맵) */")
rep("* 4500 / 5000 /* c1628: 박격포 HP 4500 (스테이지 1 쉬움) */", "* 4100 / 5000 /* c1651: 박격포 HP 4100 (첫 맵) */")
rep("CH_TC_HW_CD = 6,", "CH_TC_HW_CD = 6 / 1.25 /* c1651: 공격 속도 25% 빠르게 */,")
# ── c1651: 훈련병 HP 15% 낮춤 ──
rep("c.maxHp * 0.8 * 2 / 3 /* c1538: 체력 3분의 1 더 줄임 */;", "c.maxHp * 0.8 * 2 / 3 /* c1538: 체력 3분의 1 더 줄임 */ * 0.85 /* c1651: 15% 낮춤 */;")
pathlib.Path('c1651_patch.py').write_text('C1651_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
