import pathlib
s = pathlib.Path('c1239.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 진압 로봇 섞기: 동료 40~49마리 24초마다 1대 · 50마리 이상 24초마다 2대 (군사 로봇 출동과 따로 · 40 아래면 시계 멈춤)
rep("let chRbT = 0, chRbOn = false,", "let chSgDT = 24 /* c1240: 진압 로봇 출동 시계 */, chRbT = 0, chRbOn = false,")
rep("    if (an >= 20 && !chRb20) { chRb20 = true; chRoboOut(2); }",
    "    if (an >= 20 && !chRb20) { chRb20 = true; chRoboOut(2); }\n    if (an >= 40 && (chSgDT -= dt) <= 0) { chSgDT = 24; chRoboOut(an >= 50 ? 2 : 1, true); }   // c1240: 진압 로봇 — 40~49마리 24초마다 1대 · 50마리 이상 2대")
rep("  function chRoboOut(n) {", "  function chRoboOut(n, sg = false) {   /* c1240: sg = 진압 로봇 */")
rep("const c = addCitizen(q.x + (i - (n - 1) / 2) * 0.9, q.z, null, 'soldier'); chNoMix = nm; chMakeRobot(c);",
    "const c = addCitizen(q.x + (i - (n - 1) / 2) * 0.9, q.z, null, sg ? 'police' : 'soldier'); chNoMix = nm; if (sg) chMakeSg(c); else chMakeRobot(c);")
rep("function chDispReset() { chDispT = -1; chDispStage = 0; chRbT = 0;", "function chDispReset() { chDispT = -1; chDispStage = 0; chRbT = 0; chSgDT = 24 /* c1240 */;")
pathlib.Path('c1240_patch.py').write_text('C1240_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
