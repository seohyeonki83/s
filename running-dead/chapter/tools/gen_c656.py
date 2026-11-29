import pathlib
s = pathlib.Path('c655.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c656: 스테이지 1 서브 미션 — 보물상자 쉬움 11 · 보통 11 · 어려움 15 · 동료는 셋 다 100마리
rep("n === 1 && d === 'n' ? 15 : n === 1 && d === 'h' ? 12 : 0,", "n === 1 && d === 'n' ? 11 : n === 1 && d === 'h' ? 15 : 0,   /* c656 */")
rep("chMisAlly = (n, d) => n === 1 && d === 'e' ? 50", "chMisAlly = (n, d) => n === 1 && d === 'e' ? 100   /* c656 */")
pathlib.Path('c656_patch.py').write_text('C656_R = ' + repr(R) + '\n')
print(len(R))
