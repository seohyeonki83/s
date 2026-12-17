import pathlib
s = pathlib.Path('c1446.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("c.hp = c.maxHp = c.maxHp * CH_TB_COREK * ({ n: 0.7, h: 0.65 }[CH_DIF] || 1);", "c.hp = c.maxHp = c.maxHp * CH_TB_COREK * ({ n: 0.7, h: 0.65 }[CH_DIF] || 1); chTbBossBar(c);")
rep("b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 /* c1422: 공장 체력 2배 */; if (b.hpBar) { b.hpDisp = b.hp; b.hpBar.scale.x = barW(b, false); }", "b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 /* c1422: 공장 체력 2배 */; chTbBossBar(b); if (b.hpBar) { b.hpDisp = b.hp; b.hpBar.scale.x = barW(b, false); }")
rep("  function chTbCore(c) {", "  function chTbBossBar(b) { if (!b.hpBar || b.oneBar) return; b.oneBar = true; b.hpBar.scale.y = 3 * 0.7; for (const m of b.hpBar.children) m.renderOrder += UI_ME + 60 - UI; b.hpBar.scale.x = barW(b, false); }   /* c1447: 핵 · 공장 체력바 = 보스 차량과 똑같이 (빨강 한 줄 · 같은 길이 · 같은 굵기 · 같은 그리는 순서) */\n  function chTbCore(c) {")
import pathlib; pathlib.Path('c1447_patch.py').write_text('C1447_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
