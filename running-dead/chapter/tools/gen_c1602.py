import pathlib
s = pathlib.Path('c1601.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.jkR = c.r - BODY * 1.5 * CH_UK /* 커진 만큼 더 멀리서 닿는다 */;", "c.jkR = c.r - BODY * 1.5 * CH_UK + 0.6 /* 커진 만큼 더 멀리서 닿는다 · c1602: +0.6 */;")
rep("if (d > MELEE + (c.jkR || (c.tcSh ? c.r - BODY : 0)) /* c1531: 큰 건잭 · c1540: 큰 방패 군인 */ || !chSameSp(z.space, c.space)) {",
    "if ((d > MELEE + (c.jkR || (c.tcSh ? c.r - BODY : 0)) && !(c.tcJack && chJkStk(c, z, d, MELEE + c.jkR, dt))) /* c1531: 큰 건잭 · c1540: 큰 방패 군인 · c1602: 벽에 끼면 */ || !chSameSp(z.space, c.space)) {")
rep("  function chTcJack(x, z) {", """  /* c1602: 건잭이 1.5초 동안 더 못 다가가면 조금 먼 거리에서도 때린다 */
  function chJkStk(c, z, d, R, dt) {
    if (c.jkZ !== z || d < (c.jkBd || 1e9) - 0.2) { c.jkZ = z; c.jkBd = d; c.jkT = 0; return false; }
    c.jkT += dt; return c.jkT > 1.5 && d <= R + 1.2;
  }
  function chTcJack(x, z) {""")
pathlib.Path('c1602_patch.py').write_text('C1602_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
