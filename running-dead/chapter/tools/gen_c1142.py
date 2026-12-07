import pathlib
s = pathlib.Path('c1141.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("const chStrB = () => 0.05 * chTrait('str');", "const chStrB = () => 4 / 30 * chTrait('str') /* c1142: 괴력 10단계 +4 */;")
rep("function chArmF(z) { return (7 + (CHAPTER && z ? 0.3 * chEuZ(z, '_pow') /* c844 */ : 0)",
    "function chArmF(z) { return ((CHAPTER ? 8 /* c1142: 덩치 = 나 6 + 2 · 동료 8 */ : 7) + (CHAPTER && z ? 0.4 /* c1142: 덩치 힘 10단계 +4 */ * chEuZ(z, '_pow') /* c844 */ : 0)")
pathlib.Path('c1142_patch.py').write_text('C1142_R = ' + repr(R) + '\n'); print('GEN_OK')
