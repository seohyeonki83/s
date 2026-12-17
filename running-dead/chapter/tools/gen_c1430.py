import pathlib
s = pathlib.Path('c1429.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_DISC_N = 5, CH_DISC_P = 5, CH_DISC_O = 3;", "const CH_DISC_N = CH_TYPEB ? 8 : 5, CH_DISC_P = CH_TYPEB ? 8 : 5, CH_DISC_O = CH_TYPEB ? 6 : 3;   /* c1430: 타입 B 8 · 8 · 6 */")
rep("const CH_DISC_PR = [0.8, 0.6, 0.4, 0.2];", "const CH_DISC_PR = CH_TYPEB ? [0.9, 0.7, 0.5, 0.3] /* c1430: 타입 B 90 → 30 */ : [0.8, 0.6, 0.4, 0.2];")
import pathlib; pathlib.Path('c1430_patch.py').write_text('C1430_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
