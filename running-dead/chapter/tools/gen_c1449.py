import pathlib
s = pathlib.Path('c1448.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("(crowd.get(b) || 0) < CROWD_MAX)) { bd = d; best = b; }", "(crowd.get(b) || 0) < CROWD_MAX || (CHAPTER && (b.core || b.tbFac)) /* c1449: 핵 · 공장은 보스 차량처럼 붙는 수 제한 없음 */)) { bd = d; best = b; }")
import pathlib; pathlib.Path('c1449_patch.py').write_text('C1449_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
