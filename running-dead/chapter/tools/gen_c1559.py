import pathlib
s = pathlib.Path('c1558.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    const t = car.gtP; car.gtP = null; if (car.gbike", "    if (car.gbike && car.qm) car.qm.visible = false;   /* c1559: 터지면 물음표도 사라진다 */\n    const t = car.gtP; car.gtP = null; if (car.gbike")
pathlib.Path('c1559_patch.py').write_text('C1559_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
