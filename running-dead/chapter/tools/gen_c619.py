import pathlib
s = pathlib.Path('c618.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
rep("if (CHAPTER && b.sniper && b.kind === 'citizen') { const pool =", "if (false && CHAPTER && b.sniper && b.kind === 'citizen') { const pool =")   # c619: 저격수 장비 없앰
pathlib.Path('c619_patch.py').write_text('C619_R = ' + repr(R) + '\n')
print(len(R))
