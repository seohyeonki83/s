import pathlib, re
s = pathlib.Path('c1636.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const CH_MIS_EZ = 0.8, CH_MIS_EZT = 1.2,", "const CH_MIS_A_ALLY = { e: 20, n: 40, h: 50 }, CH_MIS_A_CHEST = { e: 6, n: 6, h: 6 } /* c1637: 서브 미션은 거의 거저 — A 동료 20 · 40 · 50 · 보물상자 6 · 6 · 6 */, CH_MIS_EZ = 0.8, CH_MIS_EZT = 1 /* c1637: 시간은 표 그대로 */,")
rep("const chMisChest = (n, d) => chMisEzN(chMisChest0(n, d)),", "const chMisChest = (n, d) => CH_MIS_A_CHEST[d] !== undefined ? CH_MIS_A_CHEST[d] : chMisEzN(chMisChest0(n, d)),")
rep("chMisAlly = (n, d) => chMisEzN(chMisAlly0(n, d)),", "chMisAlly = (n, d) => !CH_TC && CH_MIS_A_ALLY[d] !== undefined ? CH_MIS_A_ALLY[d] : chMisEzN(chMisAlly0(n, d)),")
rep("CH_TC_SUBT = { e: 290, n: 300, h: 310 }", "CH_TC_SUBT = { e: 400, n: 500, h: 600 } /* c1637 */")
rep("CH_TB_SUBT = { e: 215, n: Math.round(310 * 0.85 / 5) * 5, h: Math.round(410 * 0.85 / 5) * 5 }", "CH_TB_SUBT = { e: 300, n: 350, h: 450 } /* c1637 */")
rep("key === 'linger' /* c1502", "key === 'parasite' /* c1637: 분열세포 25 · 36.7 · 48.3 · 60% */ ? (st >= 1 ? 25 + (CH_GMAX.parasite - 25) * (Math.min(4, st) - 1) / 3 : 0) : key === 'linger' /* c1502")
rep("parasite: 50, teeth", "parasite: 60 /* c1637: 50 → 60 */, teeth")
rep("20% 확률로 작은 좀비", "25% 확률로 작은 좀비", 2)
pathlib.Path('c1637_patch.py').write_text('C1637_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
