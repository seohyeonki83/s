import pathlib
s = pathlib.Path('c620.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c621: 건트럭 — 우리 눈에 띄어도 느려지지 않는다 (눈에 띄기 전 속도 = 경찰차의 90% 그대로). 불도저 · 장갑차는 전과 같다 (띄면 느려지고 돌진)
rep("const spd = (car.tkSeen ? CAR_SPEED * CH_TR_SPD.sedan * CH_TR_SLOW / 2 * 1.2 :", "const spd = (car.tkSeen && !car.gt   /* c621: 건트럭은 보여도 자동차 속도 그대로 */ ? CAR_SPEED * CH_TR_SPD.sedan * CH_TR_SLOW / 2 * 1.2 :")
rep("const v = spd * 1.2, want = Math.atan2(car.gtOz, car.gtOx);", "const v = spd   /* c621: 빠져나갈 때도 같은 속도 (전엔 1.2배) */, want = Math.atan2(car.gtOz, car.gtOx);")
pathlib.Path('c621_patch.py').write_text('C621_R = ' + repr(R) + '\n')
print(len(R))
