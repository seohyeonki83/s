import pathlib
s = pathlib.Path('c1348.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("drone: 20 /* c1344: 5 → 20 */,", "drone: 60 /* c1349: 20 → 60 (c1344: 5 → 20) */,")
rep("const chLimDrone = (w) => { const b = Math.floor((w - 1) / 10); if (!chLimDrT[b]) { const o = b === 0 ? 3 : 0 /* c1343: 웨이브 1 ~ 3에는 절대 드론 없음 (4 ~ 10 중 2개) */, m = 10 - o, a = Math.floor(Math.random() * m); let c = Math.floor(Math.random() * (m - 1)); if (c >= a) c++; chLimDrT[b] = [a + o, c + o]; } return chLimDrT[b].includes((w - 1) % 10); };   // 드론은 웨이브 10개 중 2개에서만",
    "const chLimDrone = (w) => { const b = Math.floor((w - 1) / 15); if (!chLimDrT[b]) { const o = b === 0 ? 3 : 0 /* c1343: 웨이브 1 ~ 3에는 절대 드론 없음 */; chLimDrT[b] = [o + Math.floor(Math.random() * (15 - o))]; } return chLimDrT[b].includes((w - 1) % 15); };   // c1349: 드론은 웨이브 15개 중 딱 1개에서만 (전: 10개 중 2개)")
import pathlib; pathlib.Path('c1349_patch.py').write_text('C1349_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
