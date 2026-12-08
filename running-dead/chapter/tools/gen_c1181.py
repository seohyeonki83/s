import pathlib
s = pathlib.Path('c1180.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("    const an = chMisAllyN(); if (!isZombie(me) || an < 30) return;",
    """    const an = chMisAllyN(); if (!isZombie(me)) return;
    if (an >= 10 && !chRb10) { chRb10 = true; chRoboOut(1); }   // c1181: 10마리 처음 모이면 1대
    if (an >= 20 && !chRb20) { chRb20 = true; chRoboOut(2); }   // c1181: 20마리 처음 모이면 2대
    if (an < 30) return;""")
rep("    chRbT = cd;\n    const site", "    chRbT = cd; chRoboOut(1);\n  }\n  function chRoboOut(n) {                   // c1181: 군사 로봇 n대 출동 (경찰 출동과 같은 방식)\n    const site")
rep("const nm = chNoMix; chNoMix = true; const c = addCitizen(q.x, q.z, null, 'soldier'); chNoMix = nm; chMakeRobot(c);\n    c.calls.push(site.clone()); c.met = true; c.disp = true;",
    "for (let i = 0; i < n; i++) { const nm = chNoMix; chNoMix = true; const c = addCitizen(q.x + (i - (n - 1) / 2) * 0.9, q.z, null, 'soldier'); chNoMix = nm; chMakeRobot(c);\n    c.calls.push(site.clone()); c.met = true; c.disp = true; }")
rep("  let chRbT = 0, chRbOn = false;", "  let chRbT = 0, chRbOn = false, chRb10 = false, chRb20 = false;")
pathlib.Path('c1181_patch.py').write_text('C1181_R = ' + repr(R) + '\n'); print('GEN_OK')
