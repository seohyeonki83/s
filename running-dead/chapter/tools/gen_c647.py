import pathlib
s = pathlib.Path('c646.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c647: 스테이지 1 쉬움 — 보물상자 12 → 10개
rep("chMisChest = (n, d) => n === 1 && d === 'e' ? 12   /* c643 */ :", "chMisChest = (n, d) => n === 1 && d === 'e' ? 10   /* c647 · c643 */ :")
pathlib.Path('c647_patch.py').write_text('C647_R = ' + repr(R) + '\n')
print(len(R))
