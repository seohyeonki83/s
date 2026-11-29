import pathlib
s = pathlib.Path('c650.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c651: 스테이지 1 어려움 서브 미션 — 보물상자 20개 부수기 · 동료 130마리 모으기
rep("n === 1 && d === 'n' ? 15 : 0,", "n === 1 && d === 'n' ? 15 : n === 1 && d === 'h' ? 20 : 0,   /* c651 */")
rep("n === 1 && d === 'n' ? 100 : CH_MIS_T[d][1];", "n === 1 && d === 'n' ? 100 : n === 1 && d === 'h' ? 130 : CH_MIS_T[d][1];   /* c651 */")
pathlib.Path('c651_patch.py').write_text('C651_R = ' + repr(R) + '\n')
print(len(R))
