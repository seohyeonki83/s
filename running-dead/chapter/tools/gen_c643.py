import pathlib
s = pathlib.Path('c642.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c643: 스테이지 1 쉬움 서브 미션 — 보물상자 12개 · 동료 50마리
rep("chMisChest = (n, d) => n === 1 && d === 'e' ? 10 :", "chMisChest = (n, d) => n === 1 && d === 'e' ? 12   /* c643 */ :")
rep("chMisAlly = (n, d) => n === 1 && d === 'e' ? 30 :", "chMisAlly = (n, d) => n === 1 && d === 'e' ? 50   /* c643 */ :")
pathlib.Path('c643_patch.py').write_text('C643_R = ' + repr(R) + '\n')
print(len(R))
