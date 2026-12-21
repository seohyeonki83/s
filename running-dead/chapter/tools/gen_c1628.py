import pathlib
s = pathlib.Path('c1627.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.hp = c.maxHp = chTcBigHp() * 0.85 /* c1598: 건잭 HP 15% ↓ */;", "c.hp = c.maxHp = chTcBigHp() * 3700 / 5000 /* c1628: 건잭 HP 3700 (스테이지 1 쉬움) */;")
rep("c.hp = c.maxHp = chTcBigHp() * 0.85 /* c1598: 곡사포 HP 15% ↓ */ * 1.15 /* c1608: 박격포 본체 HP 15% ↑ */;", "c.hp = c.maxHp = chTcBigHp() * 4500 / 5000 /* c1628: 박격포 HP 4500 (스테이지 1 쉬움) */;")
rep("* 1.05 /* c1608: 보스 본체 HP 5% ↑ */", "* 1.05 /* c1608: 보스 본체 HP 5% ↑ */ * 0.9 /* c1628: 보스 본체 HP 10% ↓ */")
rep("C.vt += CH_TD ? 30 : 40", "C.vt += (CH_TD ? 30 : 40) * 1.15 /* c1628: 보스 스킬 쿨타임 15% 느리게 */")
rep("M.tcW += CH_TC_FCD * K;", "M.tcW += CH_TC_FCD * K * 1.15 /* c1628: 출동 쿨타임 15% 느리게 */;")
rep("sc += c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }", "sc += c.tcJack || c.tcHow ? 1e4 /* c1628: 건잭 · 박격포는 산성 무조건 먼저 */ : c.boss ? 40 : CH_BOMB_PT[chTier(c)]; }")
pathlib.Path('c1628_patch.py').write_text('C1628_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
