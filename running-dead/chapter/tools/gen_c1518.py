import pathlib
s = pathlib.Path('c1517.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# 타입 B 공장 위 진압 무기 — 소스에서 그대로 떼어 온다
i = s.index("b.tbSg = true; chGunShape(b, 'shotgun');"); j = s.index("b.tbSgB = T; }", i) + len("b.tbSgB = T; }")
SG = s[i:j]; assert s.count(SG) == 1
# 검문소 기본 터렛 — 소스에서 그대로 떼어 온다
i = s.index("t.robot = t.turret = true; chRobotAny = true; t.noLure = true; t.fixed = true;"); j = s.index("chAddGun(t, 0.6, 0.2, 0x1a1d21);", i) + len("chAddGun(t, 0.6, 0.2, 0x1a1d21);")
TU = s[i:j]; assert 'chB' not in TU and 'X' not in TU.replace('0x', ''), TU[:200]

# ── 타입 C 공장 — 지붕에 타입 B 공장과 같은 진압 무기 · 출고 문 양옆에 기본 터렛 2대
rep("    if (b.aimGun) { b.mesh.remove(b.aimGun); b.aimGun = null; } b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7;\n    b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95;",
    "    if (b.aimGun) { b.mesh.remove(b.aimGun); b.aimGun = null; } b.mesh.geometry = chREmpty; b.r = H * 1.05; b.halfH = 0.7; " + SG + "   /* c1518: 지붕 진압 무기 (타입 B 공장과 같은 것) */\n"
    "    b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95;")
rep("    const M = { i, x, z, ux, uz, D0, g, g1, g2, glow, light, stk, wh, roll: 0, body: b, dead: false, sm: Math.random() * 0.3, pop: 0, gone: false }; b.tbM = M; return M;",
    "    const M = { i, x, z, ux, uz, D0, g, g1, g2, glow, light, stk, wh, roll: 0, body: b, dead: false, sm: Math.random() * 0.3, pop: 0, gone: false, tur: [] }; b.tbM = M;\n"
    "    for (const sd of [-1, 1]) { const lx = H + 0.45, lz = sd * 1.6, [tx, tz] = chTcW(M, lx, lz), t = addCitizen(tx, tz, square(tx, tz), 'soldier');   /* c1518: 출고 문 양옆 기본 터렛 (검문소 터렛과 같은 것) · 공장과 같이 움직인다 */\n"
    "      " + TU + " t.tcLx = lx; t.tcLz = lz; t.pin = [tx, tz]; M.tur.push(t); }\n"
    "    return M;")
rep("      const b = M.body; M.x = -M.ux * M.D0 * D; M.z = -M.uz * M.D0 * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);",
    "      const b = M.body; M.x = -M.ux * M.D0 * D; M.z = -M.uz * M.D0 * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);\n"
    "      for (const t of M.tur) if (t.kind === 'citizen' && t.hp > 0) { const [tx, tz] = chTcW(M, t.tcLx, t.tcLz); t.foot.x = tx; t.foot.z = tz; t.pin = [tx, tz]; }   /* c1518: 문 옆 터렛도 같이 */")

pathlib.Path('c1518_patch.py').write_text('C1518_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
