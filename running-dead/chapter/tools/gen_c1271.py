import pathlib
s = pathlib.Path('c1270.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("d === 'e' ? 40 /* c1255: 쉬움 50 → 40 */", "d === 'e' ? 35 /* c1271: 쉬움 40 → 35 */ /* c1255: 쉬움 50 → 40 */")
pathlib.Path('c1271_patch.py').write_text('C1271_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
