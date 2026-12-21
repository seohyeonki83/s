import pathlib
s = pathlib.Path('c1588.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("M.tur.push(t);", "M.tur.push(t); if (chC) chC.dr.push({ c: t, w: false, p: 1 }) /* c1589: 부속 터지면 장비 · 무기 하나 */;")
rep("M.shr.push(c); return c;", "M.shr.push(c); if (chC) chC.dr.push({ c, w: false, p: 1 }) /* c1589: 부속 터지면 장비 · 무기 하나 */; return c;")
rep("    for (const t of M.tur) chTcGdOff(t);   /* c1544:", "    for (const t of M.tur.concat(M.shr)) t.tcNoDr = 1;   /* c1589: 공장째 터질 때 딸려 사라지는 부속은 안 떨군다 */\n    for (const t of M.tur) chTcGdOff(t);   /* c1544:")
rep("if (al(d.c)) continue; C.dr.splice(i, 1); chTcDrop(", "if (al(d.c) || (d.p && d.c.hp > 0 && !d.c.tcNoDr)) continue; C.dr.splice(i, 1); if (d.p && d.c.tcNoDr) continue; chTcDrop(")
pathlib.Path('c1589_patch.py').write_text('C1589_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
