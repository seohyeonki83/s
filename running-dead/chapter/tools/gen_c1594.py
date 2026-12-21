import pathlib
s = pathlib.Path('c1593.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    if (k <= 3) { const F = k === 3 ? ['robot', 'tr', 'tr', 'tr', 'trbot']", "    const r4 = Math.random();   /* c1594: 3차 변신 후 — 30% 방패 군인 + 훈련병 3 · 30% 저격수 + 훈련병 3 · 40% 훈련병 3 + 훈련 로봇 */\n    if (k <= 3 || r4 >= 0.3) { const F = k === 4 ? (r4 < 0.6 ? ['sniper', 'tr', 'tr', 'tr'] : ['tr', 'tr', 'tr', 'trbot']) : k === 3 ? (Math.random() < 0.5 ? ['robot', 'tr', 'tr', 'tr', 'trbot'] : ['tr', 'tr', 'tr', 'trbot']) /* c1594: 2차 변신 후 반반 */")
rep("F = k === 3 ? ['tr', 'tr', 'tr', 'trbot'] : ['sniper', 'tr', 'tr', 'tr'];", "F = k === 3 ? ['tr', 'tr', 'tr', 'trbot'] : ['tr', 'tr', 'tr'] /* c1594: 방패 군인 + 훈련병 3 */;")
rep("chTcDrop(M.x, M.z, true) /* 공장 — 무기 하나 확정 */", "chTcDrop(M.x - 0.8, M.z, true); chTcDrop(M.x + 0.8, M.z, 'g') /* c1595: 보스 몸통 — 무기 하나 + 장비 하나 */ /* 공장 — 무기 하나 확정 */")
rep("const P = (w ? CH_WPN5 : CH_ITEMS).filter((k) => !chFull(k));", "const P = (w === 'g' ? CH_ITEMS.filter((k) => !CH_WPN5.includes(k)) /* c1595: 장비만 */ : w ? CH_WPN5 : CH_ITEMS).filter((k) => !chFull(k));")
rep("CH_TC_STT = [60, 130, 200]", "CH_TC_STT = [50, 140, 230] /* c1594: 변신 간격 50 · 90 · 90초 */")
pathlib.Path('c1594_patch.py').write_text('C1594_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
