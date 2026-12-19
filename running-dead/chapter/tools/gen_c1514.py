import pathlib
s = pathlib.Path('c1513.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const chUpCost = (k) => CH_UP_COST + chUpRound();", "const chUpCost = (k) => CH_UP_COST + Math.floor(chUpRound() / 2) /* c1514: 레벨 2마다 +1 (50 · 50 · 51 · 51 …) */;")
pathlib.Path('c1514_patch.py').write_text('C1514_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
