import pathlib
s = pathlib.Path('c1484.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 방패 로봇 (타입 B): 체력 15% ↓ · 체력바 = 보스처럼 빨강 한 줄
rep("* 2 /* c1448: 2배 */;", "* 2 /* c1448: 2배 */ * 0.85 /* c1485: 15% ↓ */;")
rep("c.shMax = c.shHp = c.hp = c.maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK; if (c.hpBar) { c.hpDisp = c.hp; c.hpBar.scale.x = barW(c, false); }",
    "c.shMax = c.shHp = c.hp = c.maxHp = CH_HP_CAP * 3 * chObjK() * CH_TB_SH_HPK; chTbBossBar(c); if (c.hpBar) { c.hpDisp = c.hp; c.hpBar.scale.x = barW(c, false); }   /* c1485: 보스처럼 한 줄 */")
pathlib.Path('c1485_patch.py').write_text('C1485_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
