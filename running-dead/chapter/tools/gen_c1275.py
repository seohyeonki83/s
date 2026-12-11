import pathlib
s = pathlib.Path('c1274.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("? (CHAPTER ? chWpnMax() : 10) : 5)", "? (CHAPTER ? chWpnMax() : 10) : CHAPTER ? 4 /* c1275: 장비 4단계 */ : 5)")
rep(": (CHAPTER ? 5 /* c1102: 장비 5단계 */ : 10);", ": (CHAPTER ? 4 /* c1275: 장비 4단계 */ /* c1102: 장비 5단계 */ : 10);")
pathlib.Path('c1275_patch.py').write_text('C1275_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
