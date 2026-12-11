import pathlib
s = pathlib.Path('c1277.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
old = "    car.g.scale.set(CH_TK_K * (car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ : 1), 1, CH_TK_K * (car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ : 1));"
new = "    if (car.dozer) { car.kw *= 0.8; car.kl *= 0.8; }   /* c1278: 불도저 덩치 · 충돌 5분의 1 ↓ */\n    car.g.scale.set(CH_TK_K * (car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ : car.dozer ? 0.8 /* c1278 */ : 1), 1, CH_TK_K * (car.gt ? 0.8 * 0.9 * 0.75 /* c1205: 그림도 4분의 1 ↓ */ : car.dozer ? 0.8 /* c1278 */ : 1));"
rep(old, new)
rep("hl = CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, hw = CAR_W * (car.gt ? car.kw : CH_TK_K) / 2 * 0.85;", "hl = CAR_L * car.kl / 2, hw = CAR_W * car.kw / 2 * 0.85;   /* c1278: 제 크기 (불도저도) */")
rep("dust(car.x + Math.cos(car.h) * CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, car.z + Math.sin(car.h) * CAR_L * (car.gt ? car.kl : CH_TK_KL) / 2, 8, 1.2);", "dust(car.x + Math.cos(car.h) * CAR_L * car.kl / 2, car.z + Math.sin(car.h) * CAR_L * car.kl / 2, 8, 1.2);   /* c1278 */")
pathlib.Path('c1278_patch.py').write_text('C1278_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
