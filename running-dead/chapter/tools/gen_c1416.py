import pathlib
s = pathlib.Path('c1415.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SH_HPK = 0.7 * 1.5 /* c1398: 방패 로봇 체력 1.5배 */;", "CH_TB_SH_HPK = 0.7 * 1.5 /* c1398: 방패 로봇 체력 1.5배 */ * 0.9 /* c1416: 10% ↓ */;")
rep("CH_TB_SQ_P = 80 /* c1401: 120 → 80점 */,", "CH_TB_SQ_P = 90 /* c1416: 80 → 90점 */ /* c1401: 120 → 80점 */,")
rep("add(Math.round(W * (1.5 * 1.3 * 1.5 * 1.7 - 1)), '');", "add(Math.round(W * (1.5 * 1.3 * 1.5 * 1.7 * 4 / 3 /* c1416: 하양 지금의 3분의 1 더 */ - 1)), '');")
import pathlib; pathlib.Path('c1416_patch.py').write_text('C1416_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
