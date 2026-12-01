import pathlib, re
s = pathlib.Path('c775.mjs').read_text()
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
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c776: 장비 최대 6단계 (노랑 ★3 · 빨강 ★3) — 효과는 6단계에 맞춰 다시 나눔 · 최대치 변경 ══
#   가속 바이러스 100% · 단단한 주먹 150% · 운동화 50% · 촉매제 50% · 혈액팩 100% · 줄기세포 60초 → 30초 · 분열세포 50% · 잔류제 50%
#   방탄복 · 틀니 · 산성 폭발 · 산성 강도 · 백과사전은 최대치 그대로 (6단계에 맞춰 나눔)
# 단계 → 효과 단계: lvE = lv × 5/6 (6단계 = 예전 10단계 효과 5)
rep("ITEM[k].passive ? lv(k) / 2 : lv(k);", "ITEM[k].passive ? lv(k) * 5 / 6 /* c776: 장비 6단계 */ : lv(k);")
rep(": 10;   /* c504: 장비도 10단계 (가방은 3) */", ": (CHAPTER ? 6 : 10);   /* c776: 장비 6단계 (노랑 ★3 · 빨강 ★3) */   /* c504: 장비도 10단계 (가방은 3) */")
rep("{ const f = CH_STAT[k]; CH_STAT[k] = (n) => f(n / 2); }", "{ const f = CH_STAT[k]; CH_STAT[k] = (n) => f(n * 5 / 6); }")
rep("{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(n / 2); }", "{ const S = CH_SHORT[k], f = S[1]; S[1] = (n) => f(n * 5 / 6); }")
rep("const chStarsK = (k, n) => CHAPTER && n >= chLvMax(k) ? 'MAX' :", "const chStarsK = (k, n) => CHAPTER && n >= chLvMax(k) ? 'MAX' : CHAPTER && k !== 'bag' && ITEM[k] && ITEM[k].passive ? `<span style=\"color:#ffd34d\">${'★'.repeat(Math.min(3, n))}</span>${n > 3 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 3)}</span>` : ''}` /* c776: 장비 노랑 ★3 · 빨강 ★3 */ :")
# 실제 효과
rep("rageK = () => 0.1 + 0.1 * lvE('rage');", "rageK = () => 0.1 + 0.18 * lvE('rage') /* c776: 최대 100% */;")
rep("dmg *= 1 + (CHAPTER ? 0.15 : 0.5) * (1 + lvE('crowbar'));", "dmg *= 1 + (CHAPTER ? 0.15 + 0.27 * lvE('crowbar') /* c776: 최대 150% */ : 0.5 * (1 + lvE('crowbar')));")
rep("(CHAPTER && owned.shoes ? 0.05 * (1 + lvE('shoes')) : 0)", "(CHAPTER && owned.shoes ? 0.05 + 0.09 * lvE('shoes') /* c776: 최대 50% */ : 0)")
rep("function chCatB() { return CHAPTER && owned.catalyst ? 0.05 * (1 + lvE('catalyst')) : 0; }", "function chCatB() { return CHAPTER && owned.catalyst ? 0.05 + 0.09 * lvE('catalyst') /* c776: 최대 50% */ : 0; }")
rep("0.12 * (lv('blood') > 0 ? 0.5 : 1)", "(lv('blood') > 0 ? 0.88 / 6 : 0.12) /* c776: 획득 12% · 6번 강화로 100% */")
rep("const reviveCd = () => CHAPTER ? 120 * Math.pow(0.9, lvE('revive')) : 120;", "const reviveCd = () => CHAPTER ? 60 - 6 * lvE('revive') /* c776: 60초 → 30초 */ : 120;")
rep("Math.random() < 0.2 + 0.05 * lvE('parasite')", "Math.random() < 0.2 + 0.06 * lvE('parasite') /* c776: 최대 50% */")
rep("function chLingK() { return CHAPTER && owned.linger ? 1 + 0.05 * (1 + lvE('linger')) : 1; }", "function chLingK() { return CHAPTER && owned.linger ? 1.05 + 0.09 * lvE('linger') /* c776: 최대 50% */ : 1; }")
rep("(2 + 2.5 * lv(CHAPTER ? 'vest' : 'absorb'))", "(2 + 2.5 * (CHAPTER ? lv('vest') * 10 / 6 /* c776: 6단계에 예전 10단계 */ : lv('absorb')))")
# 설명 (CH_STAT · 효과 단계 x)
rep("rage: (n) => `30초마다 동료 1명 · 공격 속도 +${10 + 10 * n}%`,", "rage: (n) => `30초마다 동료 1명 · 공격 속도 +${chEuF(10 + 18 * n)}%`,")
rep("crowbar: (n) => `건물·사물 피해 +${15 * (1 + n)}% (나·동료)`,", "crowbar: (n) => `건물·사물 피해 +${chEuF(15 + 27 * n)}% (나·동료)`,")
rep("shoes: (n) => `나·동료 이동 속도 +${5 * (1 + n)}%`,", "shoes: (n) => `나·동료 이동 속도 +${chEuF(5 + 9 * n)}%`,")
rep("parasite: (n) => `확률 ${20 + 5 * n}%`,", "parasite: (n) => `확률 ${chEuF(20 + 6 * n)}%`,")
rep("linger: (n) => `감전·산성·유혹 시간 +${5 * (1 + n)}%`,", "linger: (n) => `감전·산성·유혹 시간 +${chEuF(5 + 9 * n)}%`,")
rep("revive: (n) => `체력 가득으로 부활 · 쿨타임 ${Math.round(120 * Math.pow(0.9, n))}초`,", "revive: (n) => `체력 가득으로 부활 · 쿨타임 ${Math.round(60 - 6 * n)}초`,")
rep("catalyst: (n) => `변이 좀비 공격력·최대 체력 +${5 * (1 + n)}%`,", "catalyst: (n) => `변이 좀비 공격력·최대 체력 +${chEuF(5 + 9 * n)}%`,")
rep("blood: (n) => `내 최대 체력 +${12 * (1 + n)}%`,", "blood: (n) => `내 최대 체력 +${chEuF(12 + 17.6 * n)}%`,")
rep("vest: (n) => `원거리 공격 ${10 * (1 + n)}% 감소 · 밀림 ${2 + 2.5 * n} 감소`,", "vest: (n) => `원거리 공격 ${chEuF(10 * (1 + n))}% 감소 · 밀림 ${chEuF(2 + 5 * n)} 감소`,")
# CH_SHORT (카드 한 줄)
subs("    book: ['쿨타임', (n) => `-${5 + 9 * n}%`], bag:", [("rage: ['공속', (n) => `+${10 + 10 * n}%`]", "rage: ['공속', (n) => `+${chEuF(10 + 18 * n)}%`]"), ("crowbar: ['건물', (n) => `+${15 * (1 + n)}%`]", "crowbar: ['건물', (n) => `+${chEuF(15 + 27 * n)}%`]")])
subs("    shoes: ['이동', (n) => `+${5 * (1 + n)}%`], parasite:", [("shoes: ['이동', (n) => `+${5 * (1 + n)}%`]", "shoes: ['이동', (n) => `+${chEuF(5 + 9 * n)}%`]"), ("parasite: ['확률', (n) => `${20 + 5 * n}%`]", "parasite: ['확률', (n) => `${chEuF(20 + 6 * n)}%`]"), ("linger: ['지속', (n) => `+${5 * (1 + n)}%`]", "linger: ['지속', (n) => `+${chEuF(5 + 9 * n)}%`]"), ("catalyst: ['변이', (n) => `+${5 * (1 + n)}%`]", "catalyst: ['변이', (n) => `+${chEuF(5 + 9 * n)}%`]"), ("blood: ['체력', (n) => `+${12 * (1 + n)}%`]", "blood: ['체력', (n) => `+${chEuF(12 + 17.6 * n)}%`]"), ("revive: ['쿨타임', (n) => `${Math.round(120 * Math.pow(0.9, n))}초`]", "revive: ['쿨타임', (n) => `${Math.round(60 - 6 * n)}초`]")])
# CH_BADGE
rep("const CH_BADGE = { rage: () => '+' + (10 + 10 * lvE('rage')) + '%', absorb: () => '흡수 ' + (2 + 2.5 * lvE('absorb')), crowbar: () => '+' + 15 * (1 + lvE('crowbar')) + '%', shoes: () => '+' + 5 * (1 + lvE('shoes')) + '%' };",
    "const CH_BADGE = { rage: () => '+' + Math.round(10 + 18 * lvE('rage')) + '%', absorb: () => '흡수 ' + (2 + 2.5 * lvE('absorb')), crowbar: () => '+' + Math.round(15 + 27 * lvE('crowbar')) + '%', shoes: () => '+' + Math.round(5 + 9 * lvE('shoes')) + '%' };   /* c776 */")
# 자세히 (T 블록 — n = 강화 단계, 효과 단계 = n × 5/6)
E = "(n * 5 / 6)"
subs("      book: ['무기 쿨타임 단축',", [("5 + 9 * n / 2", "5 + 9 * " + E)])
subs("      rage: ['30초마다 동료 한 명 가속화',", [("10 + 10 * n / 2", "10 + 18 * " + E)])
subs("      crowbar: ['건물·사물 피해 증가',", [("15 * (1 + n / 2)", "15 + 27 * " + E)])
subs("      vest: ['총격 피해와 밀림 감소',", [("10 * (1 + n / 2)", "10 * (1 + " + E + ")"), ("밀림 저항 ${1 + n}", "밀림 저항 ${Math.round(1 + n * 10 / 6)}")])
subs("      shoes: ['나와 동료들의 이동속도 증가',", [("5 * (1 + n / 2)", "5 + 9 * " + E)])
subs("      catalyst: ['변이된 좀비들의 공격력과 체력 증가',", [("5 * (1 + n / 2)", "5 + 9 * " + E)])
subs("      blood: ['내 최대 체력 증가',", [("12 * (1 + n / 2)", "12 + 17.6 * " + E)])
subs("      revive: ['되살아남',", [("재사용까지 2분이 걸립니다.", "재사용까지 1분이 걸립니다."), ("Math.round(120 * Math.pow(0.9, lvE('revive')))", "Math.round(60 - 6 * lvE('revive'))"), ("Math.round(120 * Math.pow(0.9, n / 2))", "Math.round(60 - 6 * " + E + ")")])
subs("      teeth: ['감염 속도·회복량 증가',", [("(1 + n / 2) / 3", "(1 + " + E + ") / 3"), ("100 / 3 * (1 + n / 2)", "100 / 3 * (1 + " + E + ")")])
subs("      acid: ['동료가 죽으면서 폭발',", [("30 + 10 * n / 2", "30 + 10 * " + E), ("(n / 2) / 5", E + " / 5")])
subs("      acidp: ['산성 도트 데미지 증가',", [("1 + n / 2", "1 + " + E)])
subs("      parasite: ['감염 시 작은 좀비 추가',", [("20 + 5 * n / 2", "20 + 6 * " + E)])
subs("      linger: ['지속 시간 증가',", [("5 * (1 + n / 2)", "5 + 9 * " + E)])
pathlib.Path('c776_patch.py').write_text('C776_R = ' + repr(R) + '\n')
print(len(R))
