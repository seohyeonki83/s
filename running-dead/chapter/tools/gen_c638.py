import pathlib
s = pathlib.Path('c637.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c638: 불도저 체력 5% · 밀대(밀어붙이기 · 돌진) 피해 5% 올림
rep("car.dozer = true; car.massK = 2;   /* c492: 불도저 무게 반 (40 → 20) */ car.hpK *= 0.8 * 0.8 * 0.75 * 0.85", "car.dozer = true; car.massK = 2;   /* c492: 불도저 무게 반 (40 → 20) */ car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 1.05   /* c638: 5% */")
rep("(CHAPTER && car.tank ? (car.dozer || car.gt ? 0.85 : 0.85 * 1.5) : 1)", "(CHAPTER && car.tank ? (car.dozer ? 0.85 * 1.05   /* c638: 불도저 5% */ : car.gt ? 0.85 : 0.85 * 1.5) : 1)")
pathlib.Path('c638_patch.py').write_text('C638_R = ' + repr(R) + '\n')
print(len(R))
