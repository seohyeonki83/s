import pathlib
s = pathlib.Path('c1128.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    R.append((a, b))
rep("car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 0.8 * 0.8   /* c632: 20% 더 */;", "car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 0.8 * 0.8   /* c632: 20% 더 */ * 1.2 /* c1129: 건트럭 체력 20% ↑ */;")
rep("car.kw = CH_TK_K * 0.8; car.kl = CH_TK_KL * 0.8;", "car.kw = CH_TK_K * 0.8 * 0.9; car.kl = CH_TK_KL * 0.8 * 0.9 /* c1129: 덩치 · 충돌 10% ↓ */;")
rep("car.g.scale.set(CH_TK_K * (car.gt ? 0.8 : 1), 1, CH_TK_K * (car.gt ? 0.8 : 1));", "car.g.scale.set(CH_TK_K * (car.gt ? 0.8 * 0.9 : 1), 1, CH_TK_K * (car.gt ? 0.8 * 0.9 : 1));   /* c1129 */")
rep("const st = 2.2 * dt, nh", "const st = 2.2 * 1.4 /* c1129: 건트럭 도는 빠르기 40% ↑ */ * dt, nh")
for t in ["(c.gtCar ? 1 :"]:
    for i, l in enumerate([x for x in s.split('\n') if t in x]):
        a = '\n' + l + '\n'; assert s.count(a) == 1
        R.append((a, '\n' + l.replace("(c.gtCar ? 1 :", "(c.gtCar ? 0.95 /* c1129: 건트럭 공격 5% ↓ */ :") + '\n'))
rep("* CH_SG_HPK * 1.15 /* c965: 15% ↑ */", "* CH_SG_HPK * 1.15 /* c965: 15% ↑ */ * 1.15 /* c1129: 진압 로봇 체력 15% ↑ */")
rep("c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 /* c759", "c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 * 1.15 /* c1129: 진압 공속 15% 느리게 */ /* c759")
rep("c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 : 1)", "c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 * 1.15 /* c1129 */ : 1)")
pathlib.Path('c1129_patch.py').write_text('C1129_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
