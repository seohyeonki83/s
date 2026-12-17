import pathlib
s = pathlib.Path('c1436.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_CORES = { e: 1, n: 2, h: 3 }", "CH_TB_CORES = { e: 1, n: 3, h: 4 } /* c1437: 보통 2 → 3 · 어려움 3 → 4 */")
rep("const CH_TB_SK_T = 10 /* c1425: 15 → 10초 */", "const CH_TB_SK_T0 = 10 /* c1425: 15 → 10초 */, chTbSkT = () => CH_TB_SK_T0 * (CH_DIF === 'h' ? 1.3 : CH_DIF === 'n' ? 1.2 : 1) /* c1437: 보통 20% · 어려움 30% 느리게 */")
rep("c.skT = -i * CH_TB_SK_T / n;", "c.skT = -i * chTbSkT() / n;")
rep("c.skT += dt; if (c.skT >= CH_TB_SK_T) { c.skT -= CH_TB_SK_T;", "c.skT += dt; if (c.skT >= chTbSkT()) { c.skT -= chTbSkT();")
rep("const p = Math.max(0, c.skT) / CH_TB_SK_T,", "const p = Math.max(0, c.skT) / chTbSkT(),")
rep("const x = cx + (i - (n - 1) / 2) * 3.2 /* c1402: 좁아진 보스 공간 — 5 → 3.2 */, c = addCitizen(x, cz, square(x, cz), 'sniper'); chTbCore(c);", "const x = cx + (i - (n - 1) / 2) * (n > 3 ? (R[2] - R[0] - 3.9 /* 핵 지름 (r 1.93) */) / (n - 1) : 3.2) /* c1437: 4개면 보스 공간 안에 들어가게 좁힌다 */ /* c1402: 좁아진 보스 공간 — 5 → 3.2 */, c = addCitizen(x, cz, square(x, cz), 'sniper'); chTbCore(c);")
import pathlib; pathlib.Path('c1437_patch.py').write_text('C1437_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
