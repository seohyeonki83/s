import pathlib
s = pathlib.Path('c1108.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("v: (L) => `가운데 피해 ×${chEuF(2 + 0.3 * L)}` },", "v: (L) => `중심부 피해 ×${chEuF(2 + 0.3 * L)}` },   /* c1109: 가운데 → 중심부 */")
L = [l for l in s.split('\n') if l.startswith("      gas: ['부패가스를 뿌립니다.'")]
assert len(L) == 1 and '가운데일수록' in L[0]
R.append((L[0], L[0].replace('가운데일수록', '중심부일수록')))
rep("['가운데 피해', '×' + chEuF(chGasM())]", "['중심부 피해', '×' + chEuF(chGasM())]")
pathlib.Path('c1109_patch.py').write_text('C1109_R = ' + repr(R) + '\n'); print('GEN_OK')
