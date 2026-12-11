import pathlib
s = pathlib.Path('c1267.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chRbT = d >= 4 ? 12 : 20;", "chRbT = 22 /* c1268: 루프 22초 */;")
rep("const cd = an >= 40 ? 12 : 20;", "const cd = 22;   /* c1268: 30 이상 루프 모두 22초 */")
rep("0.93 /* c904 */ * 1.15 /* c1267: 군사 로봇 체력 15% ↑ */;", "0.93 /* c904 */ * 1.15 /* c1267: 군사 로봇 체력 15% ↑ */ * 1.25 /* c1268: 군사 로봇 체력 25% ↑ */;")
rep("c.maxHp * 0.75 /* c1249: 진압 로봇 체력 25% ↓ */", "c.maxHp * 1.25 /* c1268: 진압 로봇 체력 25% ↑ */ * 0.75 /* c1249: 진압 로봇 체력 25% ↓ */")
pathlib.Path('c1268_patch.py').write_text('C1268_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
