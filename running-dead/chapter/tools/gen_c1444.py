import pathlib
s = pathlib.Path('c1443.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    const R = CH_MAP.zones[1]; return [(R[0] + R[2]) / 2 + rand(-6, 6), R[1] + CH_MAP.ring / 2 + rand(-0.8, 0.8)];", "    { const b = chB.base, hw = (b.x1 - b.x0) / 2 - 1.2; return [(b.x0 + b.x1) / 2 + rand(-hw, hw), chB.cz + 4.8 + CAR_W / 2 + rand(0.8, 1.6)]; }   /* c1444: 남은 건널목이 없으면 — 보스 지역 안, 핵 앞 바리케이드 바로 앞(남쪽)에서 */")
import pathlib; pathlib.Path('c1444_patch.py').write_text('C1444_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
