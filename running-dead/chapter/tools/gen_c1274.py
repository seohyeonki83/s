import pathlib
s = pathlib.Path('c1273.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("d === 'e' ? 35 /* c1271: 쉬움 40 → 35 */", "d === 'e' ? 30 /* c1274: 쉬움 35 → 30 */ /* c1271: 쉬움 40 → 35 */")
pathlib.Path('c1274_patch.py').write_text('C1274_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
