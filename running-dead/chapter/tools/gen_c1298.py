import pathlib
s = pathlib.Path('c1297.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("(CHAPTER && isZombie(b) && !car.tr ? 0.95 /* c897: 적 차량 5% */ : 1)", "(CHAPTER && isZombie(b) && !car.tr ? 0.95 /* c897: 적 차량 5% */ * 0.96 /* c1298: 전체 4% ↓ (c1297) — 돌진도 난이도에 물린다 */ : 1)")
rep("CH_SK * (car.tr ? 1 : 0.95 /* c897 */)", "CH_SK * (car.tr ? 1 : 0.95 /* c897 */ * 0.96 /* c1298: 전체 4% ↓ (c1297) — 적 차에 치일 때도 */)")
pathlib.Path('c1298_patch.py').write_text('C1298_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
