import pathlib
s = pathlib.Path('c1148.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("    const T = ARMOR_KT * r / 10, D = SNIPER_KD * r / 10, V = D * 4 / (1 - Math.exp(-4 * T));\n    if (z.mode === 'pounce') stopPounce(z);\n    return giveKnock(z, z.foot.x - sx, z.foot.z - sz, V, T);",
    "    const T = ARMOR_KT * r / 10 * 1.2, D = SNIPER_KD * r / 10 * 1.2 /* c1149: 적 공격 넉백 시간 · 거리 20% ↑ */, V = D * 4 / (1 - Math.exp(-4 * T));\n    if (z.mode === 'pounce') stopPounce(z);\n    chKnK = 1.2; const ok = giveKnock(z, z.foot.x - sx, z.foot.z - sz, V, T); chKnK = 1; return ok;")
rep("  function chKnock(z, sx, sz, k) {", "  let chKnK = 1;   /* c1149: 적 공격 넉백일 때 흡수복도 같이 1.2배 */\n  function chKnock(z, sx, sz, k) {")
rep("absorbAmt() * (CHAPTER ? 2 / 3 : 1) /* c1138 */", "absorbAmt() * (CHAPTER ? 2 / 3 : 1) /* c1138 */ * chKnK /* c1149 */")
pathlib.Path('c1149_patch.py').write_text('C1149_R = ' + repr(R) + '\n'); print('GEN_OK')
