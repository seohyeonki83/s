import pathlib
s = pathlib.Path('c1254.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chMisAlly = (n, d) => d === 'e' ? 50   /* c658 */", "chMisAlly = (n, d) => d === 'e' ? 40 /* c1255: 쉬움 50 → 40 */   /* c658 */")
pathlib.Path('c1255_patch.py').write_text('C1255_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
