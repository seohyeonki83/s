import pathlib
s = pathlib.Path('c1311.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1312: 벽 · 문 · 사물 · 금고가 받는 피해 = 일반 피해 그대로. 난이도(CH_SK)는 피해를 나누는 대신 체력에 곱한다 (부서지는 대수는 그대로)
rep("  function chCarObj(car, deco) {", "  function chObjK(car) { return CHAPTER && !(car && (car.tank || car.cvy)) ? CH_SK : 1; }   /* c1312: 벽 · 문 · 사물 · 금고 체력 = 난이도만큼 (적 체력과 같은 방식). 보스 차량은 hpK에 이미 들어 있고, 군인차 부대(cvy)는 예전부터 빠져 있다 */\n  function chCarObj(car, deco) {")
rep("if (CHAPTER && CH_SK !== 1 && (v.kind === 'obj' || v.kind === 'safe') && !(v.car && (v.car.tank || v.car.cvy))) dmg /= CH_SK;", "/* c1312: 벽 · 사물도 일반 피해 그대로 — 난이도는 체력 쪽 (chObjK) */")
rep("if (o.inv || !(o.hp > 0)) continue; o.hp -= d / CH_SK;", "if (o.inv || !(o.hp > 0)) continue; o.hp -= d;   /* c1312 */")
rep("o.hp -= d / (o.car && (o.car.tank || o.car.cvy) ? 1 : CH_SK);", "o.hp -= d;   /* c1312 */")
rep("const gd = (CH_GOO_DOT + chAcidB()) * CH_UPK.atk / (CH_SK !== 1 && !car.tank && !car.cvy ? CH_SK : 1);", "const gd = (CH_GOO_DOT + chAcidB()) * CH_UPK.atk;   /* c1312 */")
# 체력 쪽
rep("hp: MY_DAMAGE * 9.5, maxHp: MY_DAMAGE * 9.5,", "hp: MY_DAMAGE * 9.5 * chObjK(car), maxHp: MY_DAMAGE * 9.5 * chObjK(car),   /* c1312 */")
rep("b.hp = b.maxHp = SAFE_HP;", "b.hp = b.maxHp = SAFE_HP * chObjK();   /* c1312 */")
rep("if (CHAPTER && B.parent) o.hp = o.maxHp = MY_DAMAGE * 3.5 * (o.L.ext || B.type === 'jail' ? 1.5 : 1);", "if (CHAPTER && B.parent) o.hp = o.maxHp = MY_DAMAGE * 3.5 * (o.L.ext || B.type === 'jail' ? 1.5 : 1); o.hp = o.maxHp = o.maxHp * chObjK();   /* c1312: 문 체력 = 난이도만큼 (벽은 집 문 체력에서 나오므로 같이 오른다) */")
rep("u = hd ? hd.maxHp : MY_DAMAGE * 3.5;", "u = hd ? hd.maxHp : MY_DAMAGE * 3.5 * chObjK();   /* c1312 */")
rep("const car = cars[cars.length - 1], hp = barr ? CH_HP_CAP * 3 : MY_DAMAGE * 9.5", "const car = cars[cars.length - 1], hp = (barr ? CH_HP_CAP * 3 : MY_DAMAGE * 9.5) * chObjK() /* c1312 */")
rep("const hp = MY_DAMAGE * 9.5 * (car.hpK || 1);", "const hp = MY_DAMAGE * 9.5 * (car.hpK || 1) * chObjK(car);   /* c1312 */")
rep("b.hp = b.maxHp = MY_DAMAGE * P.hits * (P.hits >= 4 ? CH_FURN_CUT : 1);", "b.hp = b.maxHp = MY_DAMAGE * P.hits * (P.hits >= 4 ? CH_FURN_CUT : 1) * chObjK();   /* c1312 */")
rep("hp: CH_SLAB_HP * D.hp * (D.hp >= 1.2 ? CH_FURN_CUT : 1), maxHp: CH_SLAB_HP * D.hp * (D.hp >= 1.2 ? CH_FURN_CUT : 1),", "hp: CH_SLAB_HP * D.hp * (D.hp >= 1.2 ? CH_FURN_CUT : 1) * chObjK(), maxHp: CH_SLAB_HP * D.hp * (D.hp >= 1.2 ? CH_FURN_CUT : 1) * chObjK(),   /* c1312 */")
rep("G.obj.hp = G.obj.maxHp = CH_HP_CAP * 3 * 2;", "G.obj.hp = G.obj.maxHp = CH_HP_CAP * 3 * 2 * chObjK();   /* c1312 */")
# 적 쪽이 사물을 부수는 경로 (절대값 피해) — 체력이 오른 만큼 같이 올려서 지금과 같은 시간에 부서지게
rep("o.obj.hp -= MY_DAMAGE * 9.5 / 1.5 * chDt * (ds ? 1 + 2 * T.tkM : 1);", "o.obj.hp -= MY_DAMAGE * 9.5 / 1.5 * chDt * (ds ? 1 + 2 * T.tkM : 1) * chObjK(o);   /* c1312 */")
rep("b.hp -= Math.max(300 * HPK, (b.maxHp || 100 * HPK) / 1.2) * chDt;", "b.hp -= Math.max(300 * HPK * chObjK(), (b.maxHp || 100 * HPK * chObjK()) / 1.2) * chDt;   /* c1312 */")
rep("b.hp -= CAR_HIT_DMG * 3 * sp / CAR_SPEED;", "b.hp -= CAR_HIT_DMG * 3 * sp / CAR_SPEED * chObjK();   /* c1312 */")
pathlib.Path('c1312_patch.py').write_text('C1312_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
