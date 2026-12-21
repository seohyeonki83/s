import pathlib
s = pathlib.Path('c1596.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("if (has(1)) for (const sd of [-1, 1]) { const t = chTcRoofTur(M, -0.45, sd * 0.98, 1);", "if (has(1)) for (const sd of [0] /* c1597: 지붕 터렛은 처음부터 끝까지 1개 */) { const t = chTcRoofTur(M, -0.45, sd * 0.98, 1);")
rep("if (has(4)) for (const sd of [-1, 1]) { const P = chTcSnMk(M, sd);", "if (has(4)) for (const sd of [0] /* c1597: 저격 터렛도 1개 */) { const P = chTcSnMk(M, sd);")
pathlib.Path('c1597_patch.py').write_text('C1597_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
