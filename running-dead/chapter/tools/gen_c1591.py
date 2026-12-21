import pathlib
s = pathlib.Path('c1590.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CHAPTER && c.tbFac) return;   /* c1429:", "if (CHAPTER && c.tbFac && !c.tcFac) return;   /* c1591: 군수공장은 기계 — 산성 묻는다 */ /* c1429:")
rep("if (e.goo || (CHAPTER && e.tbFac) /* c1429:", "if (e.goo || (CHAPTER && e.tbFac && !e.tcFac) /* c1591: 군수공장은 기계 — 산성 묻는다 */ /* c1429:")
rep("* 2 * 1000 / 4469 /* c1588: 기관포 장갑 1000", "* 2 * 500 / 4469 /* c1591: 기관포 장갑 500 */ /* c1588: 기관포 장갑 1000")
pathlib.Path('c1591_patch.py').write_text('C1591_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
