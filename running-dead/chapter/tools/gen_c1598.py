import pathlib
s = pathlib.Path('c1597.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep(": CHAPTER && c.boss ? 99 : DANGER(c), d });", ": CHAPTER && c.boss ? 99 : CHAPTER && c.tcFac ? 6 /* c1598: 보스(군수공장) 몸통 = 저격수와 같은 감전 1순위 */ : DANGER(c), d });")
rep("c.tcJack = true; if (chC) chC.dr.push({ c, w: true }) /* c1519: 죽으면 무기 */; c.hp = c.maxHp = chTcBigHp();", "c.tcJack = true; if (chC) chC.dr.push({ c, w: true }) /* c1519: 죽으면 무기 */; c.hp = c.maxHp = chTcBigHp() * 0.85 /* c1598: 건잭 HP 15% ↓ */;")
rep("c.tcHow = true; c.hp = c.maxHp = chTcBigHp();", "c.tcHow = true; c.hp = c.maxHp = chTcBigHp() * 0.85 /* c1598: 곡사포 HP 15% ↓ */;")
pathlib.Path('c1598_patch.py').write_text('C1598_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
