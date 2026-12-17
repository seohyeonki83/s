import pathlib
s = pathlib.Path('c1452.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("W: W / 2 * 1.15 /* c1402: 보스 공간 가로 = 절반의 1.15배 — 가운데로 움푹 */, H: 20.4 + 3.3 /* c1403: 공장을 뒤로 뺀 만큼 */", "W: W / 2 * 1.15 + 2.4 /* c1402: 보스 공간 가로 = 절반의 1.15배 — 가운데로 움푹 */ /* c1453: 공장 셋 들어가게 +2.4 */, H: 20.4 + 3.3 /* c1403: 공장을 뒤로 뺀 만큼 */ + CH_TB_MK_BK /* c1453: 가운데 공장 뒤로 뺀 만큼 */")
rep("cz = R[1] + 2.0 + 6.8 /* c1403: 공장과 2배 거리 */", "cz = R[1] + 2.0 + CH_TB_MK_BK + 6.8 /* c1403: 공장과 2배 거리 */")
rep("mk = [-1, 1].map((sg, i) => chTbMachine(cx + sg * (n > 1 ? 3.4 : 3.2) /* c1402 */, R[1] + 2.0 /* c1403 */, i));", "mk = [-1, 1].map((sg, i) => chTbMachine(cx + sg * 4.6 /* c1453: 가운데 공장 자리 (전: 3.4) */, R[1] + 2.0 + CH_TB_MK_BK /* c1403 */, i));\n    if (CH_DIF === 'h') { mk.push(chTbMachine(cx, R[1] + 2.0, 2)); mk.forEach((M, i) => { M.t = CH_TB_MK_T / 3 * (i + 1); }); }   // c1453: 어려움 = 가운데 공장 하나 더 · 양옆보다 공장 세로 절반 뒤 · 셋이 엇갈려 만든다")
rep("  function chWorldGenB3(M, seed0) {", "  const CH_TB_MK_BK = 3.4 / 2;                  // c1453: 가운데 공장이 뒤로 빠진 만큼 (공장 세로 절반)\n  function chWorldGenB3(M, seed0) {")
import pathlib; pathlib.Path('c1453_patch.py').write_text('C1453_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
