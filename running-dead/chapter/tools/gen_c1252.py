import pathlib
s = pathlib.Path('c1251.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# 진압 로봇 사거리: 처음(c1248)의 50% → 75% (2/3 × 1.125)
rep("* 0.75 /* c1250: 4분의 1 더 ↓ */", "* 1.125 /* c1252: 처음의 75% (c1250 4분의 1 더 ↓ 대신) */")
rep("* 2 / 3 /* c1249: 다가가는 거리도 3분의 1 ↓ */ * 0.75 /* c1250 */", "* 2 / 3 /* c1249: 다가가는 거리도 3분의 1 ↓ */ * 1.125 /* c1252 */")
rep("0.5 * 0.85 * 0.85 * 2 / 3 /* c1249 */ * 0.75 /* c1250 */ : 1)", "0.5 * 0.85 * 0.85 * 2 / 3 /* c1249 */ * 1.125 /* c1252 */ : 1)")
# 각도 c1251 취소: 76° → 90°
rep("const SG_ARC = Math.PI * 76 / 180 /* c1251: 90° → 76° (양옆 7°씩) */", "const SG_ARC = Math.PI * 90 / 180 /* c1252: c1251 (76°) 취소 */")
pathlib.Path('c1252_patch.py').write_text('C1252_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
