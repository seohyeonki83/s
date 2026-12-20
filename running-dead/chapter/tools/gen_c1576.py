import pathlib
s = pathlib.Path('c1575.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (CHAPTER && c.tbFac) c.stunT = 0;", "if (CHAPTER && c.tbFac && !c.tcFac /* c1576: 군사시설은 기계 — 감전된다 */) c.stunT = 0;")
rep("(CHAPTER && (c.tbFac || c.tcGd /* c1544", "(CHAPTER && ((c.tbFac && !c.tcFac /* c1576 */) || c.tcGd /* c1544")
rep("if (o.kind !== 'citizen' || o.dead || o.tbFac ||", "if (o.kind !== 'citizen' || o.dead || (o.tbFac && !o.tcFac) /* c1576 */ ||")
rep("owned.crowbar && chMach(v) && !v.tbFac /* c1428", "owned.crowbar && chMach(v) && !(v.tbFac && !v.tcFac) /* c1576: 군사시설은 기계 보너스 */ /* c1428")
rep("|| (CHAPTER && v.tbFac) /* c1429", "|| (CHAPTER && v.tbFac && !v.tcFac) /* c1429")
rep("|| (CHAPTER && v.tbFac) /* c1428", "|| (CHAPTER && v.tbFac && !v.tcFac) /* c1428")
rep("|| c.gtCar || c.tcGd /* c1544: 기관포 장갑 */", "|| c.gtCar || c.tcFac /* c1576: 군사시설은 오작동 없음 */ || c.tcGd /* c1544: 기관포 장갑 */")
pathlib.Path('c1576_patch.py').write_text('C1576_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
