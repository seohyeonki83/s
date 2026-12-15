import pathlib
s = pathlib.Path('c1372.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (CHAPTER && c.mopHunt && isZombie(me) && c.state !== 'super') {   /* c1259:", "if (CHAPTER && c.mopHunt && isZombie(me) && c.state !== 'super' && !(c.limW && c.state !== 'normal') /* c1373: 한계 도전 적 — 경계 · 싸움 · 패닉 · 쉬기에 들어가면 일반 맵처럼 그걸 한다 (전: 바로 normal로 되돌려 계속 다가오며 쏨) */) {   /* c1259:")
import pathlib; pathlib.Path('c1373_patch.py').write_text('C1373_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
