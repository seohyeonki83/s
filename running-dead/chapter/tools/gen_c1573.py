import pathlib
s = pathlib.Path('c1572.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("      for (const b of bodies) if (b.kind === 'citizen' && b.hp > 0 && !isZombie(b) && !b.fixed && !b.pin && !b.tcFac && !b.turret) push(b); }",
    "      for (const b of bodies) if (b.kind === 'citizen' && b.hp > 0 && !isZombie(b) && !b.fixed && !b.pin && !b.tcFac && !b.turret) push(b);\n"
    "      for (const car of cars) if (car.gt && car.state !== 'parked') push({ foot: car, r: CAR_W * (car.kw || 1) * 0.55 }); }   /* c1573: 건바이크 · 건트럭도 공장을 뚫고 들어가지 못하게 */")
pathlib.Path('c1573_patch.py').write_text('C1573_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
