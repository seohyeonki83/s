import pathlib
s = pathlib.Path('c1207.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 건트럭 (쉬움 보스): 속도 10% 빠르게 — 제 속도 2.055 → 2.26 (내 속도 4.20)
#    c1205 에서 민첩해진 대신 3분의 1 줄였던 속도를 10% 되돌린다. 움직임 규칙 (꺾기 · 후진 · 벽 부수기) 은 제 속도에 대한 비율로 재므로 그대로.
rep("(car.gt ? 0.85 * 0.8 * 0.8 * (2 / 3) /* c1205: 민첩해진 대신 3분의 1 느리게 */ : 1)",
    "(car.gt ? 0.85 * 0.8 * 0.8 * (2 / 3) * 1.1 /* c1208: 10% 빠르게 */ /* c1205: 민첩해진 대신 3분의 1 느리게 */ : 1)")

pathlib.Path('c1208_patch.py').write_text('C1208_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
