import pathlib
s = pathlib.Path('c1581.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (k <= 2) { const F = k === 0 ?", "if (k <= 3) { const F = k === 3 ? ['robot', 'tr', 'tr', 'tr', 'trbot'] /* c1582: 2차 변신 후 — 군사 로봇 + 훈련병 3 + 훈련 로봇 */ : k === 0 ?")
rep(": k === 1 ? ['tr', 'robot'] : Math.random() < 0.5 ? ['soldier', 'tr', 'tr', 'trbot'] : ['robot', 'tr', 'tr', 'trbot']",
    ": k === 1 ? ['tr', 'robot'] : Math.random() < 0.5 ? ['tr', 'tr', 'trbot'] : ['soldier', 'tr', 'tr'] /* c1582: 1차 변신 후 — 반반 훈련병 2 + 훈련 로봇 / 군인 + 훈련병 2 */")
pathlib.Path('c1582_patch.py').write_text('C1582_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
s2 = s
rep("c.mesh.scale.setScalar(1.35) /* 몸 크기 = 군사 로봇 */; chRoboBody(c); return c;",
    "c.mesh.scale.setScalar(1.35) /* 몸 크기 = 군사 로봇 */; chRoboBody(c); for (const m of g.children) { if (m.geometry === chRBodyOut) m.geometry = chTrbSqO; else if (m.geometry === chRBodyIn) m.geometry = chTrbSqI; } return c;   /* c1582: 훈련 로봇 몸 = 정사각형 (군사 로봇 틀이 덮던 것을 바꿔 낀다) */")
rep("  function chTcTrBot(x, z) {", "  const chTrbSqO = chRRect(CH_RB_H, CH_RB_H, 0.13).scale(0.9, 0.9, 1), chTrbSqI = chRRect(CH_RB_H - 0.07, CH_RB_H - 0.07, 0.09).scale(0.9, 0.9, 1);   /* c1582: 훈련 로봇 정사각 몸 */\n  function chTcTrBot(x, z) {")
pathlib.Path('c1582_patch.py').write_text('C1582_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
