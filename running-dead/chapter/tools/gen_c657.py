import pathlib
s = pathlib.Path('c656.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c657: 스테이지 1 보통 보물상자 12개
rep("n === 1 && d === 'n' ? 11 : n === 1 && d === 'h' ? 15 : 0,   /* c656 */", "n === 1 && d === 'n' ? 12 : n === 1 && d === 'h' ? 15 : 0,   /* c657 · c656 */")
pathlib.Path('c657_patch.py').write_text('C657_R = ' + repr(R) + '\n')
print(len(R))
