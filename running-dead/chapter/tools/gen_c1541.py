import pathlib
s = pathlib.Path('c1540.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# c1541: 군수공장 — 때리는 거리도 막는 콜라이더(상자)에 맞춘다 (상자 겉면까지 거리 + 몸 반지름)
rep("  function chTcFacCol() {",
    "  function chTcFacD(c, x, z) {                  // c1541: 군수공장까지 '몸 중심 거리'로 친 값 — 상자 콜라이더 겉면이 몸 겉면과 같다 (근접 공격 거리 판정용)\n"
    "    const d = Math.hypot(c.foot.x - x, c.foot.z - z), M = c.tbM; if (!M || M.dead) return d;\n"
    "    const co = Math.cos(M.g.rotation.y), si = Math.sin(M.g.rotation.y), dx = x - M.x, dz = z - M.z, lx = dx * co - dz * si, lz = dx * si + dz * co;\n"
    "    const HX = CH_TC_FAC_S / 2 + 0.1, HZ = CH_TC_FAC_S / 2 + 0.9; return Math.min(d, Math.hypot(Math.max(0, Math.abs(lx) - HX), Math.max(0, Math.abs(lz) - HZ)) + (c.r || BODY));\n"
    "  }\n"
    "  function chTcFacCol() {")
rep("const d = CHAPTER && c.shR ? chTbShD(c, z.foot.x, z.foot.z) /* c1412: 방패 판까지 */ :",
    "const d = CHAPTER && c.shR ? chTbShD(c, z.foot.x, z.foot.z) /* c1412: 방패 판까지 */ : CHAPTER && c.tcFac ? chTcFacD(c, z.foot.x, z.foot.z) /* c1541 */ :")
rep("(CHAPTER && t.shR ? chTbShD(t, z.foot.x, z.foot.z) /* c1420: 방패 로봇은 방패 판까지 */ : bd)",
    "(CHAPTER && t.shR ? chTbShD(t, z.foot.x, z.foot.z) /* c1420: 방패 로봇은 방패 판까지 */ : CHAPTER && t.tcFac ? chTcFacD(t, z.foot.x, z.foot.z) /* c1541 */ : bd)")
rep("const d = CHAPTER && c.shR ? chTbShD(c, z.foot.x, z.foot.z) : Math.hypot(",
    "const d = CHAPTER && c.shR ? chTbShD(c, z.foot.x, z.foot.z) : CHAPTER && c.tcFac ? chTcFacD(c, z.foot.x, z.foot.z) /* c1541 */ : Math.hypot(", 2)
rep("for (const c of nearIn(cCells, z.foot.x, z.foot.z, 2.5, chTfBuf)) {",
    "for (const c of nearIn(cCells, z.foot.x, z.foot.z, CHAPTER && CH_TYPEC ? MELEE + 3.2 /* c1541: 군수공장 상자 끝까지 */ : 2.5, chTfBuf)) {")
rep("const d = c.shR ? chTbShD(c, z.foot.x, z.foot.z) : Math.hypot(",
    "const d = c.shR ? chTbShD(c, z.foot.x, z.foot.z) : CHAPTER && c.tcFac ? chTcFacD(c, z.foot.x, z.foot.z) /* c1541 */ : Math.hypot(")
out = "C1541_R = " + repr(R) + "\n"
pathlib.Path('c1541_patch.py').write_text(out)
print("GEN_OK", len(R))
