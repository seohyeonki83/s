import pathlib
s = pathlib.Path('c1657.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:110])
    R.append((old, new) if n == 1 else (old, new, n))
# ── c1658: 갈래 지도 스테이지 간격 = 난이도 개수대로 · 방패 군인 = 저격수와 같은 점수 ──
rep("GW = 3 * 44 + 2 * 9 + 10,", "GW = CH_DIFS.length * 44 + (CH_DIFS.length - 1) * 9 + 10 /* c1658: 난이도 개수대로 */,")
rep("function chTier(c) { return c.sniper || c.tcJack || c.tcHow ", "function chTier(c) { return c.sniper || c.tcSh /* c1658: 방패 군인도 */ || c.tcJack || c.tcHow ")
pathlib.Path('c1658_patch.py').write_text('C1658_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
