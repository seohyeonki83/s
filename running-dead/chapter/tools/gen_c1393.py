import pathlib
s = pathlib.Path('c1392.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const chTrWant = () => 2 + (Math.random() < 1 / 3 ? 1 : 0);", "const chTrWant = () => (2 + (Math.random() < 1 / 3 ? 1 : 0)) * (CH_TYPEB ? 2 : 1);   /* c1393: 타입 B — 달리는 차 2배 (수송차 · 탄 사람도 같이 2배) */")
import pathlib; pathlib.Path('c1393_patch.py').write_text('C1393_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
