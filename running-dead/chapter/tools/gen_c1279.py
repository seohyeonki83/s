import pathlib
s = pathlib.Path('c1278.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep(": d === 'n' ? 10 : d === 'h' ? 15 /* c1013", ": d === 'n' ? 8 /* c1279: 보통 10 → 8 */ : d === 'h' ? 15 /* c1013")
pathlib.Path('c1279_patch.py').write_text('C1279_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
