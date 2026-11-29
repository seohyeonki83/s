import pathlib
s = pathlib.Path('c652.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c653: 스테이지 1 어려움 서브 미션 — 보물상자 12개 · 동료 100마리
rep("n === 1 && d === 'h' ? 20 : 0,", "n === 1 && d === 'h' ? 12 : 0,")
rep("n === 1 && d === 'h' ? 130 : CH_MIS_T[d][1];", "n === 1 && d === 'h' ? 100 : CH_MIS_T[d][1];")
pathlib.Path('c653_patch.py').write_text('C653_R = ' + repr(R) + '\n')
print(len(R))
