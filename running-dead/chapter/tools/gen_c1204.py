import pathlib
s = pathlib.Path('c1203.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 건트럭 (쉬움 보스 · 2대): 체력 3분의 1 줄임 (× 2/3) · 공격력 1.5배
#    체력 = 트럭 몸 (지붕 터렛은 체력이 없다 — 트럭이 터지면 같이 터진다)
#    공격 = 지붕 터렛 총알 (8발 연사). 좀비를 쏘는 길 (shoot) · 오작동 드론을 쏘는 길 두 곳에 같은 배율이 적혀 있다.
#    치일 때 피해 · 미는 힘 · 속도 · 사거리 · 연사 간격 · 넉백은 그대로.
rep(" * 1.2 /* c1129: 건트럭 체력 20% ↑ */; car.kw = CH_TK_K * 0.8 * 0.9;",
    " * 1.2 /* c1129: 건트럭 체력 20% ↑ */ * (2 / 3) /* c1204: 건트럭 체력 3분의 1 줄임 */; car.kw = CH_TK_K * 0.8 * 0.9;")
rep("c.gtCar ? 0.95 /* c1129: 건트럭 공격 5% ↓ */",
    "c.gtCar ? 0.95 * 1.5 /* c1204: 건트럭 공격 1.5배 */ /* c1129: 건트럭 공격 5% ↓ */", 2)

pathlib.Path('c1204_patch.py').write_text('C1204_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
