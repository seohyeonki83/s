import pathlib
s = pathlib.Path('c1653.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1654: 타입 C 중간 보스 (건트럭 · 건잭 · 박격포) — 무기 하나 + 장비 하나 확정 ──
rep("  function chTcDrop(x, z, w) {", "  const chTcDrop2 = (x, z) => { chTcDrop(x - 0.8, z, true); chTcDrop(x + 0.8, z, 'g'); };   /* c1654: 무기 하나 + 장비 하나 (공장 몸통 · 중간 보스) */\n  function chTcDrop(x, z, w) {")
rep("c.tcDrop = true; chTcDrop(c.x, c.z, true); }", "c.tcDrop = true; chTcDrop2(c.x, c.z) /* c1654: 장비도 하나 */; }")
rep("chTcDrop(d.c.foot.x, d.c.foot.z, d.w); }", "if (d.w === true) chTcDrop2(d.c.foot.x, d.c.foot.z); /* c1654: 중간 보스 */ else chTcDrop(d.c.foot.x, d.c.foot.z, d.w); }")
rep("chTcDrop(M.x - 0.8, M.z, true); chTcDrop(M.x + 0.8, M.z, 'g')", "chTcDrop2(M.x, M.z)")
pathlib.Path('c1654_patch.py').write_text('C1654_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
