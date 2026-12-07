import pathlib, re
s = pathlib.Path('c1140.mjs').read_text()
R = []
pats = ["`덩치 미는 힘 +${chEuF(0.3 * L)}", "`덩치 좀비 힘 +${chEuF(0.3 * L)}", "`힘 +${chEuF(0.3 * L)}`", "`덩치 힘 +${chEuF(0.3 * P)}", "'+' + chEuF(0.3 * E(k + '_pow'))"]
new = ["`덩치 미는 힘 +${L}", "`덩치 좀비 힘 +${L}", "`힘 +${L}`", "`덩치 힘 +${P}", "'+' + E(k + '_pow')"]
for a, b in zip(pats, new):
    c = s.count(a); print(c, a)
    assert c == 1
    R.append((a, b))
pathlib.Path('c1141_patch.py').write_text('C1141_R = ' + repr(R) + '\n'); print('GEN_OK')
