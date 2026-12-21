import pathlib
s = pathlib.Path('c1595.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    z.mesh.material.color.setHex(MUT_COL[type]);\n", "    z.mesh.material.color.setHex(MUT_COL[type]); if (z.tbCol0 !== undefined) z.tbCol0 = MUT_COL[type];   /* c1596: 감전 중에 변이해도 감전이 끝날 때 변이 색이 남는다 */\n")
rep("    me.mesh.material.color.setHex(MUT_COL[type]);\n", "    me.mesh.material.color.setHex(MUT_COL[type]); if (me.tbCol0 !== undefined) me.tbCol0 = MUT_COL[type];   /* c1596: 감전 중에 각성해도 감전이 끝날 때 각성 색이 남는다 */\n")
rep("me.mut = null; me.mesh.material.color.setHex(COLOR.me);", "me.mut = null; me.mesh.material.color.setHex(COLOR.me); if (me.tbCol0 !== undefined) me.tbCol0 = COLOR.me /* c1596 */;")
rep("    z.mesh.material.color.setHex(COLOR.ally);   // v371:", "    z.mesh.material.color.setHex(COLOR.ally); if (z.tbCol0 !== undefined) z.tbCol0 = COLOR.ally /* c1596 */;   // v371:")
pathlib.Path('c1596_patch.py').write_text('C1596_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
