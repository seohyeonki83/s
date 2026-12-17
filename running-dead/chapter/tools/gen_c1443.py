import pathlib
s = pathlib.Path('c1442.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_DISC_PR = CH_TYPEB ? [0.9, 0.7, 0.5, 0.3] /* c1430: 타입 B 90 → 30 */", "CH_DISC_PR = CH_TYPEB ? [1, 0.8, 0.6, 0.4] /* c1443: 타입 B 100 → 40 */ /* c1430: 타입 B 90 → 30 */")
import pathlib; pathlib.Path('c1443_patch.py').write_text('C1443_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
