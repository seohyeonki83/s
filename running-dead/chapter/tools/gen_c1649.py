import pathlib
s = pathlib.Path('c1648.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1649: 훈련 로봇 체력 15% 낮춤 ──
rep("c.hp = c.maxHp = c.maxHp * 0.8478 /* 경찰 ÷ 주황 */;", "c.hp = c.maxHp = c.maxHp * 0.8478 /* 경찰 ÷ 주황 */ * 0.85 /* c1649: 15% 낮춤 */;")
# ── c1649: 훈련병 공격력 10% 낮춤 ──
rep("(a.tcU === 'tr' ? 0.9 * 0.9 : 1)", "(a.tcU === 'tr' ? 0.9 * 0.9 * 0.9 /* c1649: 10% 더 */ : 1)")
pathlib.Path('c1649_patch.py').write_text('C1649_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
