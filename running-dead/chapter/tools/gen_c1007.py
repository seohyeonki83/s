import pathlib, re
s = pathlib.Path('c1006.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])


# ── 스테이지 강화 · 내 성장과 어긋나던 곳 맞추기 ──
# ① 보스 차량 체력도 스테이지 강화 (건트럭 · 불도저 · 장갑차) — 체력 숫자 자체를 올린다 (받는 피해는 그대로)
sub("chCarObj(car, false); car.obj.oneBar = true;", "chCarObj(car, false); car.obj.oneBar = true;",
    "car.hpK *= CH_SK;   /* c1007: 보스 차량 체력도 스테이지 강화 (모양 · 패턴만 스테이지마다 따로) */ chCarObj(car, false); car.obj.oneBar = true;")
# ② 분홍(변이 좀비가 될 사람) 체력도 스테이지 강화
sub("c.hp = c.maxHp = GUARD_HP * (type === 'armor' ? 4 * 0.9 /* c881: 덩치 10% */ : 2) * 0.95 * 0.9 * 1.1 * 0.95 * CH_E7H; c.hpDisp = c.hp;",
    "* 0.95 * 0.9 * 1.1 * 0.95 * CH_E7H; c.hpDisp = c.hp;", "* 0.95 * 0.9 * 1.1 * 0.95 * CH_E7H * CH_SK /* c1007: 분홍도 스테이지 강화 */; c.hpDisp = c.hp;")
# ③ 판 시작 체력 = 체력 성장을 따라간다 (성장 0이면 그대로 498.5 · 최대 체력의 66%)
rep("    me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.05 /* c972: 5% ↑ */ * 1.03 /* c960: 3% ↑ */ * 1.03 * 1.05 * 1.04 : 1) /* c918: 4% 다시 · c911 · c906 */;   // c505: 성장",
    "    me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.05 /* c972: 5% ↑ */ * 1.03 /* c960: 3% ↑ */ * 1.03 * 1.05 * 1.04 : 1) /* c918: 4% 다시 · c911 · c906 */; me.mhp0 = me.maxHp;   /* c1007: 판 시작 최대 체력 (혈액팩 기준) */   // c505: 성장")
rep("    me.hp = MY_HP * (CHAPTER ? 0.8 : MY_START_HP);   /* c195: 처음 체력 80% */",
    "    me.hp = MY_HP * (CHAPTER ? 0.8 * CH_UPK.hp /* c1007: 시작 체력도 체력 성장을 따라간다 */ : MY_START_HP);   /* c195: 처음 체력 80% */")
# ④ 산성피 도트 — 벽 · 문 · 차 · 바리케이트 · 사물 · 보물상자의 체력 강화를 따른다 (보스 차량은 체력 자체가 오른다)
rep("      if (e.kind === 'safe') { if (o.inv || !(o.hp > 0)) continue; o.hp -= d; if (o.hp <= 0) breakSafe(o); continue; }",
    "      if (e.kind === 'safe') { if (o.inv || !(o.hp > 0)) continue; o.hp -= d / CH_SK;   /* c1007 */ if (o.hp <= 0) breakSafe(o); continue; }")
rep("      if (!(o.hp > 0)) continue; o.hp -= d; if (e.num) chDotPop(e.x + 0.6, e.z, CH_ACID_DOT + chAcidB());",
    "      if (!(o.hp > 0)) continue; o.hp -= d / (o.car && (o.car.tank || o.car.cvy) ? 1 : CH_SK);   /* c1007: 산성피 도트도 벽 · 사물 체력 강화를 따른다 */ if (e.num) chDotPop(e.x + 0.6, e.z, CH_ACID_DOT + chAcidB());")
# ⑤ 오작동 기계 — 로봇 · 터렛 공격은 내 공격 성장을 받고, 드론은 적 스테이지 강화 대신 내 공격 성장
rep("landHit(z, best, CH_DMG_SO * (z.turret ? 8 : 4));", "landHit(z, best, CH_DMG_SO * (z.turret ? 8 : 4) * CH_UPK.atk /* c1007: 오작동 기계도 내 공격 성장 */);")
rep("    if (CHAPTER && CH_SK !== 1 && a && (a.kind === 'citizen' || a.kind === 'drone' || a.kind === 'tank')) dmg *= CH_SK;   /* c506: 보스 공격도 */",
    "    if (CHAPTER && a && a.mad && a.kind === 'drone') dmg *= CH_UPK.atk;   /* c1007: 오작동 드론 = 적 강화 대신 내 공격 성장 (배율이 딱 1인 스테이지에서도) */ else if (CHAPTER && CH_SK !== 1 && a && (a.kind === 'citizen' || a.kind === 'drone' || a.kind === 'tank')) dmg *= CH_SK;   /* c506: 보스 공격도 */")
# ⑥ 혈액팩 — 표기(12% · 끝까지 100%)대로 실제 최대 체력 기준
rep("const d = MY_HP * CH_UPK.hp * (CHAPTER ? (lv('blood') > 0 ? 0.88 / 6 : 0.12) /* c776: 획득 12% · 6번 강화로 100% */ : 0.10);",
    "const d = (CHAPTER && me.mhp0 ? me.mhp0 /* c1007: 판 시작 최대 체력 기준 (표기대로) */ : MY_HP * CH_UPK.hp) * (CHAPTER ? (lv('blood') > 0 ? 0.88 / 6 : 0.12) /* c776: 획득 12% · 6번 강화로 100% */ : 0.10);")
pathlib.Path('c1007_patch.py').write_text('C1007_R = ' + repr(R) + '\n')
print(len(R))
