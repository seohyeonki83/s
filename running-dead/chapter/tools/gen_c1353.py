import pathlib
s = pathlib.Path('c1352.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chBarK = (b) => { const U0 = b === me ? MY_HP : ALLY_HP * 0.9 * 0.9; return Math.max(1, (b.maxHp || 0) / (4 * U0)); };",
    "const chBarK = (b) => 1;   /* c1353: 체력바 길이는 늘 같다 — 체력이 많으면 색만 겹친다 (전: 4겹을 넘으면 가로가 늘었다) */")
import pathlib; pathlib.Path('c1353_patch.py').write_text('C1353_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
