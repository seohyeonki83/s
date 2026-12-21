import pathlib
s = pathlib.Path('c1637.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("* 0.9 /* c1632: 10% 더 낮춤 */;", "* 0.9 /* c1632: 10% 더 낮춤 */ * 0.9 /* c1638: 타입 C 터렛 10% 더 낮춤 */;")
rep("(a.tcU === 'tr' ? 0.9 : 1) /* c1626: 훈련병 10% 낮춤 */;", "(a.tcU === 'tr' ? 0.9 * 0.9 : 1) /* c1626: 훈련병 10% 낮춤 · c1638: 10% 더 */;")
rep("c.dmgK = 1.5 / 0.759 / 3 /*", "c.dmgK = 1.5 / 0.759 / 3 * 0.9 /* c1638: 건잭 데미지 10% 낮춤 */ /*")
rep("c.dmgK = (sh ? 20 : 60) / 40.6", "c.dmgK = (sh ? 20 * 0.75 /* c1638: 방패 군인 25% 낮춤 */ : 60) / 40.6")
rep("function chTc2Hp(c) { c.maxHp *= 1.15;", "function chTc2Hp(c) { c.maxHp *= 1 /* c1638: 어려움 체력 +15% 없앰 */;")
rep("car.hpK *= 1.15; if (car.obj) { car.obj.maxHp *= 1.15;", "car.hpK *= 1; if (car.obj) { car.obj.maxHp *= 1 /* c1638: 어려움 체력 +15% 없앰 */;")
rep("chTcBigHp() * 3700 / 5000", "chTcBigHp() * chTcMidK() * 3700 / 5000")
rep("chTcBigHp() * 4500 / 5000", "chTcBigHp() * chTcMidK() * 4500 / 5000")
rep("chBossSpawn({ at: [x, z] }, 'gtruck'); if (h2)", "chBossSpawn({ at: [x, z] }, 'gtruck'); { const T = chTanks[chTanks.length - 1], K = chTcMidK(); if (T) { T.hpK *= K; if (T.obj) { T.obj.maxHp *= K; T.obj.hp = T.obj.maxHp; } } } if (h2)")
rep("  function chTc2Hp(c) {", "  function chTcMidK() { if (!CH_TC || !CH_RUN) return 1; const b = 0.13 * Math.max(0, CH_STG - 1) + 0.04, d = CH_DIF === 'h' ? 0.08 : CH_DIF === 'n' ? 0.04 : 0; return (1 + b / 1.02) / (1 + (b + d) / 1.02); }   /* c1638: 타입 C 중간 보스 체력은 난이도와 상관없이 쉬움과 같게 */\n  function chTc2Hp(c) {")
pathlib.Path('c1638_patch.py').write_text('C1638_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
