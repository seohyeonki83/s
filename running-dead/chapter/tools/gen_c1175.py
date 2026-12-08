import pathlib
s = pathlib.Path('c1174.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("const m = 1 + (g.M - 1) * (0.5 + 0.5 * (3 - Math.min(3, Math.floor(d / g.R * 4))) / 3) /* c1136", "const m = g.M /* c1175: 가스 안 어디든 똑같이 (겹 없앰) */ /* c1136")
rep("v: (L) => `중심부 피해 ×", "v: (L) => `피해 ×")
rep("가스 안의 적은 때리는 공격에 더 큰 피해를 입고, 중심부일수록 피해가 커집니다.", "가스 안의 적은 어디에 있든 때리는 공격에 똑같이 더 큰 피해를 입습니다.")
rep("['중심부 피해', '×' + chEuF(chGasM())]", "['피해', '×' + chEuF(chGasM())]")
pathlib.Path('c1175_patch.py').write_text('C1175_R = ' + repr(R) + '\n'); print('GEN_OK')
