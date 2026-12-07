import pathlib
s = pathlib.Path('c1139.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("    let n = z === me && owned.vest ? Math.max(1, Math.min(5, lv('vest'))) : 0;\n    if (z.mut === 'armor') { n += 2.5;",
    "    let n = z === me && owned.vest ? Math.max(1, Math.min(5, lv('vest'))) : 0;\n    if (z === me) n += 4 * Math.min(1, chTrait('str') / 30);   // c1140: 괴력 — 다 찍으면 방탄복 4개만큼 (미는 힘은 그대로)\n    if (z.mut === 'armor') { n += 2.5 + 0.4 * Math.min(10, chEuZ(z, '_pow'));   /* c1140: 덩치 힘 10단계 = 방탄복 4개만큼 더 */")
pathlib.Path('c1140_patch.py').write_text('C1140_R = ' + repr(R) + '\n'); print('GEN_OK')
