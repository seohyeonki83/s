import pathlib
s = pathlib.Path('c1317.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("function chObjK(car) { return CHAPTER && !(car && (car.tank || car.cvy)) ? CH_SK : 1; }",
    "function chObjK(car) { return CHAPTER && !(car && (car.tank || car.cvy)) ? CH_SK * CH_ALL /* c1318: 벽 · 문 · 사물 · 금고도 전체 조정을 따른다 (적 체력과 같은 100 기준) */ : 1; }")
import pathlib
pathlib.Path('c1318_patch.py').write_text('C1318_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
