import pathlib
s = pathlib.Path('c1538.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.tcTur || c.tcRoof ? 2 /* c1534: 공장 기관포 공격력 2배 */", "c.tcTur || c.tcRoof ? 2 * 2 /* c1539: 2배 더 · c1534: 공장 기관포 공격력 2배 */", 2)
rep("* 1.5 /* c1532: 1.5배 더 */; chTbBossBar(b);", "* 1.5 /* c1532: 1.5배 더 */ * 2 / 3 /* c1539: 3분의 1 줄임 */; chTbBossBar(b);")
pathlib.Path('c1539_patch.py').write_text('C1539_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
