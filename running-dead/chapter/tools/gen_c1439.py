import pathlib
s = pathlib.Path('c1438.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_LIM = { e: 250, n: 340, h: 440 } /* c1426: 30초씩 더 */", "CH_TB_LIM = { e: 250, n: 280, h: 380 } /* c1439: 보통 · 어려움 1분씩 줄임 */ /* c1426: 30초씩 더 */")
rep("CH_TB_SUBT = { e: 220, n: 310, h: 410 } /* c1426: 서브 미션 = 그전 제한 시간 */", "CH_TB_SUBT = { e: 250 * 0.85, n: 280 * 0.85, h: 380 * 0.85 } /* c1439: 서브 미션 = 제한 시간의 85% (212.5 · 238 · 323) */ /* c1426: 서브 미션 = 그전 제한 시간 */")
rep("const S = chTbSense(), a = Math.PI / 2 + rand(-Math.PI / 4, Math.PI / 4), r = S * rand(2 / 3, 1), x = c.foot.x + Math.cos(a) * r, z = c.foot.z + Math.sin(a) * r;", "const S = chTbSense(), B = chB.base, Bm = 0.8, inB = (x, z) => x >= B.x0 + Bm && x <= B.x1 - Bm && z >= B.z0 + Bm && z <= B.z1 - Bm; let x = c.foot.x, z = c.foot.z;   /* c1439: 보스 공간 밖(맵 밖)으로 안 나가게 — 안에 들어올 때까지 다시 뽑고, 그래도 밖이면 안쪽으로 */\n    for (let t = 0; t < 20; t++) { const a = Math.PI / 2 + rand(-Math.PI / 4, Math.PI / 4), r = S * rand(2 / 3, 1); x = c.foot.x + Math.cos(a) * r; z = c.foot.z + Math.sin(a) * r; if (inB(x, z)) break; }\n    x = Math.max(B.x0 + Bm, Math.min(B.x1 - Bm, x)); z = Math.max(B.z0 + Bm, Math.min(B.z1 - Bm, z));")
import pathlib; pathlib.Path('c1439_patch.py').write_text('C1439_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
