import pathlib
s = pathlib.Path('c1312.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
import re
# ── c1313: 장비 — 먹는 순간이 1단계 · 4단계 MAX · 단계마다 최대값의 4분의 1씩. 효과와 설명글이 표 하나(CH_GMAX)를 같이 쓴다
rep("  const chStars = (n) => '★'.repeat(Math.max(0, Math.min(5, n)));",
    "  /* c1313: 장비 — 먹는 순간이 1단계 · 4단계가 MAX · 단계마다 최대값의 4분의 1씩. 효과와 설명글이 이 표 하나를 같이 쓴다 (따로 적으면 어긋난다) */\n"
    "  const CH_GMAX = { linger: 70, book: 50, shoes: 50, rage: 100, catalyst: 50, blood: 100, crowbar: 200, vest: 60, vestKb: 4, vestAbs: 27, vestCnt: 6, parasite: 50, teeth: 100, teethHeal: 20, teethZ: 30, acid: 80, acidHit: 10, acidp: 6, reviveN: 8, reviveInv: 10.5 };\n"
    "  const gV = (key, st) => CH_GMAX[key] * Math.max(0, Math.min(4, st)) / 4;   /* st단계(1~4) 값 */\n"
    "  const gE = (k, key = k) => owned[k] ? gV(key, lv(k) + 1) : 0;   /* 지금 내 값 — 안 가졌으면 0 */\n"
    "  const chStars = (n) => '★'.repeat(Math.max(0, Math.min(5, n)));")
# 단계 수 · 별 · 단계 이름
rep(": (CHAPTER ? 4 /* c1275: 장비 4단계 */ /* c1102: 장비 5단계 */ : 10);",
    ": (CHAPTER ? 3 /* c1313: 먹으면 1단계 · 3번 더 먹으면 4단계 MAX */ /* c1275: 장비 4단계 */ /* c1102: 장비 5단계 */ : 10);")
rep("CHAPTER && k !== 'bag' && ITEM[k] && ITEM[k].passive ? `<span style=\"color:#ffd34d\">${'★'.repeat(Math.min(3, n))}</span>${n > 3 ? `<span style=\"color:#ff3b30\">${'★'.repeat(n - 3)}</span>` : ''}` /* c776: 장비 노랑 ★3 · 빨강 ★3 */",
    "CHAPTER && ITEM[k] && ITEM[k].passive ? `<span style=\"color:#ffd34d\">${'★'.repeat(Math.min(4, n + 1))}</span>` /* c1313: 장비는 먹은 순간이 1단계 = ★1 (가방도) */")
rep("if (!n) { if (t) t.remove(); continue; }",
    "if (!n && !(CHAPTER && el.classList.contains('pbadge')) /* c1313: 장비는 1단계부터 ★ */) { if (t) t.remove(); continue; }")
rep("${i ? i + '단계' : '처음'}", "${CHAPTER && d.passive ? (i + 1) + '단계' /* c1313 */ : i ? i + '단계' : '처음'}")
# 효과
rep("SNIPER_KD / 12 * (2 + 2.5 * (CHAPTER ? lvE('vest') * 2 /* c1276 */ /* c1102: 5단계에 예전 10단계 */ : lv('absorb')))",
    "SNIPER_KD / 12 * (CHAPTER ? gE('vest', 'vestAbs') /* c1313: 6.8 · 13.5 · 20.3 · 27 */ : 2 + 2.5 * lv('absorb'))")
rep("let n = z === me && owned.vest ? Math.max(1, Math.min(5, lv('vest'))) : 0;",
    "let n = z === me && owned.vest ? gE('vest', 'vestKb') /* c1313: 단계마다 1 (1 · 2 · 3 · 4) */ : 0;")
rep("let n = z === me && owned.vest ? 1 + lvE('vest') : 0;",
    "let n = z === me && owned.vest ? gE('vest', 'vestCnt') /* c1313: 1.5 · 3 · 4.5 · 6 */ : 0;")
rep("(CHAPTER ? 0.5 + 0.3 * lvE('crowbar') /* c1311: 50 → 200% */ : 0.5 * (1 + lvE('crowbar')))",
    "(CHAPTER ? gE('crowbar') / 100 /* c1313: 50 · 100 · 150 · 200% */ : 0.5 * (1 + lvE('crowbar')))")
rep("Math.random() < 0.2 + 0.06 * lvE('parasite') /* c776: 최대 50% */   /* c395: 처음 20% */",
    "Math.random() < gE('parasite') / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */")
rep("0.1 * (owned.teeth ? 1 + (1 + lvE('teeth')) / 3 : 1) /* c775: 틀니 10단계 30% */",
    "(0.1 + gE('teeth', 'teethHeal') / 100) /* c1313: 틀니 15 · 20 · 25 · 30% */")
rep("const vestK = (n) => CHAPTER ? 1 - 0.1 * (n + 1) : Math.pow(0.8, n + 1);",
    "const vestK = (n) => CHAPTER ? 1 - gE('vest') / 100 /* c1313: 15 · 30 · 45 · 60% (n은 안 쓴다) */ : Math.pow(0.8, n + 1);")
rep("1 / (1 + 1 / 6 * (1 + lvE('teeth')) /* c781: 최대 2배 (c775 3배) */)",
    "1 / (1 + gE('teeth') / 100 /* c1313: 감염 속도 +25 · 50 · 75 · 100% */)")
rep("(CHAPTER && owned.teeth ? 1 + 0.05 * (1 + lvE('teeth')) : 1)",
    "(CHAPTER && owned.teeth ? 1 + gE('teeth', 'teethZ') / 100 /* c1313 */ : 1)")
rep("(CHAPTER && owned.shoes ? 0.05 + 0.09 * lvE('shoes') /* c776: 최대 50% */ : 0)",
    "(CHAPTER && owned.shoes ? gE('shoes') / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */ : 0)")
rep("owned.book ? (CHAPTER ? 0.05 + 0.09 * lvE('book') : 0.07 * (1 + lvE('book'))) : 0;",
    "owned.book ? (CHAPTER ? gE('book') / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */ : 0.07 * (1 + lvE('book'))) : 0;")
rep("CHAPTER && owned.catalyst ? (1 + lvE('catalyst')) / 6 : 0;", "CHAPTER && owned.catalyst ? (lv('catalyst') + 1) / 4 /* c1313 */ : 0;")
rep("const chAcidB = () => owned.acidp ? 1 + lvE('acidp') : 0;", "const chAcidB = () => gE('acidp');   /* c1313: 1.5 · 3 · 4.5 · 6 */")
rep("const chAcidHitN = () => Math.round(3 + 7 * lvE('acid') / 5) * HPK;", "const chAcidHitN = () => gE('acid', 'acidHit') * HPK;   /* c1313: 5 · 10 · 15 · 20 */")
rep("const chAcidHit = () => Math.round(3 + 7 * lvE('acid') / 5) * HPK * CH_UPK.atk;", "const chAcidHit = () => gE('acid', 'acidHit') * HPK * CH_UPK.atk;   /* c1313 */")
rep("const n = lvE('acid'); if (Math.random() >= 0.3 + 0.1 * n) return;", "if (Math.random() >= gE('acid') / 100 /* c1313: 20 · 40 · 60 · 80% */) return;")
rep("const chReviveInv = (n = lvE('revive') /* c1276 */) => n >= 1 ? 3 + 1.875 * (n - 1) /* c1102: 5단계 */ : 0;",
    "const chReviveInv = (st = lv('revive') + 1) => CH_GMAX.reviveInv * Math.max(0, Math.min(3, st - 1)) / 3;   /* c1313: 1단계 0 · 3.5 · 7 · 10.5초 */")
rep("const chReviveN = (n = lvE('revive') /* c1276 */) => n >= 1 ? Math.round(3 + 1.25 * (n - 1)) /* c1102: 5단계 — 3 · 4 · 5 · 7 · 8 */ : 0;",
    "const chReviveN = (st = lv('revive') + 1) => Math.round(CH_GMAX.reviveN * Math.max(0, Math.min(3, st - 1)) / 3);   /* c1313: 1단계 혼자 · 3 · 5 · 8마리 */")
rep("CHAPTER && owned.linger ? 1.05 + 0.13 * lvE('linger') /* c1303: 최대 70% */ : 1;", "CHAPTER && owned.linger ? 1 + gE('linger') / 100 /* c1313: 17.5 · 35 · 52.5 · 70% */ : 1;")
rep("CHAPTER && owned.catalyst ? 0.05 + 0.09 * lvE('catalyst') /* c776: 최대 50% */ : 0;", "CHAPTER && owned.catalyst ? gE('catalyst') / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */ : 0;")
rep("(CHAPTER ? (lv('blood') > 0 ? 0.88 / 4 /* c1276: 4번 강화로 100% */ /* c1102: 5번 강화로 100% */ : 0.12) /* c776: 획득 12% · 6번 강화로 100% */ : 0.10)",
    "(CHAPTER ? CH_GMAX.blood / 400 /* c1313: 먹을 때마다 25% (4번 = 100%) */ : 0.10)")
rep("rageK = () => 0.1 + 0.18 * lvE('rage') /* c776: 최대 100% */;", "rageK = () => gE('rage') / 100 /* c1313: 25 · 50 · 75 · 100% */;")
# 설명글 — 안 쓰이는 첫 표의 장비 줄은 지운다 (아래 T 표가 덮어쓴다. c1311 때 이 죽은 줄만 고치고 진짜 줄을 놓쳤다)
a = s.index("  const CH_STAT = {"); b = s.index("\n  };", a); blk = s[a:b]
for key in ['book', 'bag', 'rage', 'crowbar', 'vest', 'shoes', 'parasite', 'teeth', 'acidp', 'linger', 'acid', 'revive', 'catalyst', 'blood']:
    m = re.search(r'\n    %s: \(n\) => [^\n]*' % key, blk); assert m, key
    rep(m.group(0), '')
rep("CH_STAT[k] = (n) => chHalfTxt(f(CHAPTER ? n * 5 / 4 /* c1276 */ : n));", "CH_STAT[k] = (n) => chHalfTxt(f(CHAPTER ? n + 1 /* c1313: 단계 (1~4) */ : n));")
rep("S[1] = (n) => chHalfTxt(f(CHAPTER ? n * 5 / 4 /* c1276 */ : n));", "S[1] = (n) => chHalfTxt(f(CHAPTER ? n + 1 /* c1313: 단계 (1~4) */ : n));")
rep("(n) => chHalfTxt(v(CHAPTER && k !== 'bag' ? n * 5 / 4 /* c1276 */ : n))", "(n) => chHalfTxt(v(CHAPTER && k !== 'bag' ? n + 1 /* c1313: 단계 (1~4) */ : n))")
# 카드 (CH_SHORT)
rep("book: ['쿨타임', (n) => `-${5 + 9 * n}%`]", "book: ['쿨타임', (st) => `-${chEuF(gV('book', st))}%`]")
rep("rage: ['공속', (n) => `+${chEuF(10 + 18 * n)}%`]", "rage: ['공속', (st) => `+${chEuF(gV('rage', st))}%`]")
rep("crowbar: ['건물', (n) => `+${chEuF(50 + 30 * n)}%`]", "crowbar: ['건물', (st) => `+${chEuF(gV('crowbar', st))}%`]")
rep("vest: ['총격', (n) => `-${10 * (1 + n)}%`]", "vest: ['총격', (st) => `-${chEuF(gV('vest', st))}%`]")
rep("shoes: ['이동', (n) => `+${chEuF(5 + 9 * n)}%`]", "shoes: ['이동', (st) => `+${chEuF(gV('shoes', st))}%`]")
rep("parasite: ['확률', (n) => `${chEuF(20 + 6 * n)}%`]", "parasite: ['확률', (st) => `${chEuF(gV('parasite', st))}%`]")
rep("teeth: ['감염', (n) => `${Math.round(100 + 100 / 6 * (1 + n))}%`]", "teeth: ['감염', (st) => `+${chEuF(gV('teeth', st))}%`]")
rep("acid: ['확률', (n) => `${30 + 10 * n}%`]", "acid: ['확률', (st) => `${chEuF(gV('acid', st))}%`]")
rep("acidp: ['도트', (n) => `+${1 + n}`]", "acidp: ['도트', (st) => `+${chEuF(gV('acidp', st))}`]")
rep("linger: ['지속', (n) => `+${chEuF(5 + 13 * n)}%`]", "linger: ['지속', (st) => `+${chEuF(gV('linger', st))}%`]")
rep("catalyst: ['변이', (n) => `+${chEuF(5 + 9 * n)}%`]", "catalyst: ['변이', (st) => `+${chEuF(gV('catalyst', st))}%`]")
rep("blood: ['체력', (n) => `+${chEuF(12 + 17.6 * n)}%`]", "blood: ['체력', (st) => `+${chEuF(gV('blood', st))}%`]")
rep("1: (n) => { const L = Math.round(n * 6 / 5); return chHas('revive') ? `${L >= 1 ? L + 2 : 0}마리` : '2분'; }", "1: (st) => chHas('revive') ? `${chReviveN(st)}마리` : '2분' /* c1313: 실제 수와 같은 식 (전엔 4 · 7마리로 나오고 실제는 3 · 6마리) */")
# 획득창 · 돋보기 (T 표)
rep("(n) => `무기 쿨타임 -${chEuF(5 + 9 * (n))}%`]", "(st) => `무기 쿨타임 -${chEuF(gV('book', st))}%`]")
rep("(n) => `${chEuF(10 + 18 * (n))}% 가속`]", "(st) => `${chEuF(gV('rage', st))}% 가속`]")
rep("(n) => `피해 +${chEuF(15 + 27 * (n))}%`]", "(st) => `피해 +${chEuF(gV('crowbar', st))}%`]   /* c1313: c1311 때 여기를 놓쳐서 옛 값(15~150%)이 나왔다 */")
rep("(n) => `원거리 피해 -${chEuF(10 * (1 + (n)))}% · 밀림 저항 ${Math.round(1 + n * 2)}`]", "(st) => `원거리 피해 -${chEuF(gV('vest', st))}% · 밀림 저항 ${chEuF(gV('vestKb', st))}`]")
rep("(n) => `이동속도 +${chEuF(5 + 9 * (n))}%`]", "(st) => `이동속도 +${chEuF(gV('shoes', st))}%`]")
rep("(n) => `공격력·체력 +${chEuF(5 + 9 * (n))}%`]", "(st) => `공격력·체력 +${chEuF(gV('catalyst', st))}%`]")
rep("(n) => `내 최대 체력 +${chEuF(12 + 17.6 * (n))}%`]", "(st) => `내 최대 체력 +${chEuF(gV('blood', st))}%`]")
rep("(n) => n >= 1 ? `좀비 ${Math.round(3 + 1.25 * (n - 1))}마리 · 무적 ${chEuF(3 + 1.875 * (n - 1))}초` : '혼자 부활 · 무적 없음'", "(st) => st >= 2 ? `좀비 ${chReviveN(st)}마리 · 무적 ${chEuF(chReviveInv(st))}초` : '혼자 부활 · 무적 없음'")
rep("(n) => `감염 속도 +${Math.round(100 / 6 * (1 + (n)))}% · 한 번 물 때 회복 ${chEuF(10 * (1 + (1 + (n)) / 3))}%`]", "(st) => `감염 속도 +${chEuF(gV('teeth', st))}% · 한 번 물 때 회복 ${chEuF(10 + gV('teethHeal', st))}%`]")
rep("(n) => `터질 확률 ${chEuF(30 + 10 * (n))}% · 폭파 데미지 ${Math.round(3 + 7 * (n) / 5) * HPK}`]", "(st) => `터질 확률 ${chEuF(gV('acid', st))}% · 폭파 데미지 ${chEuF(gV('acidHit', st) * HPK)}`]")
rep("(n) => `산성 도트 +${chEuF(1 + (n))}`]", "(st) => `산성 도트 +${chEuF(gV('acidp', st))}`]")
rep("'인간이 좀비가 될 때 20% 확률로 작은 좀비가 만들어집니다.', '인간이 좀비가 될 때 20% 확률로 작은 좀비가 만들어집니다. 작은 좀비는 3분의 1의 능력치를 가집니다.', (n) => `확률 ${chEuF(20 + 6 * (n))}%`]",
    "'인간이 좀비가 될 때 일정 확률로 작은 좀비가 만들어집니다.', '인간이 좀비가 될 때 일정 확률로 작은 좀비가 만들어집니다. 작은 좀비는 3분의 1의 능력치를 가집니다.', (st) => `확률 ${chEuF(gV('parasite', st))}%`]")
rep("\"parasite\": \"인간이 좀비가 될 때 20% 확률로 작은 좀비가 만들어집니다.", "\"parasite\": \"인간이 좀비가 될 때 일정 확률로 작은 좀비가 만들어집니다.")
rep("(n) => `감전·산성·유혹·가스·분노 시간 +${chEuF(5 + 13 * (n))}%`]", "(st) => `감전·산성·유혹·가스·분노 시간 +${chEuF(gV('linger', st))}%`]")
# 배지 숫자
rep("const CH_BADGE = { catalyst: () => '+' + (5 + 9 * lvE('catalyst')) + '%', blood: () => '+' + (12 + 17.6 * lvE('blood')) + '%' /* c1102: 설명과 같은 값 */, rage: () => '+' + Math.round(10 + 18 * lvE('rage')) + '%', absorb: () => '흡수 ' + (2 + 2.5 * lvE('absorb')), crowbar: () => '+' + Math.round(50 + 30 * lvE('crowbar')) + '%', shoes: () => '+' + Math.round(5 + 9 * lvE('shoes')) + '%' };",
    "const CH_BADGE = { catalyst: () => '+' + gE('catalyst') + '%', blood: () => '+' + gE('blood') + '%', rage: () => '+' + gE('rage') + '%', absorb: () => '흡수 ' + (2 + 2.5 * lvE('absorb')), crowbar: () => '+' + gE('crowbar') + '%', shoes: () => '+' + gE('shoes') + '%' };   /* c1313: 효과와 같은 표 */")
rep("book: () => '-' + Math.round(bookCut() * 100) + '%',", "book: () => '-' + chEuF(bookCut() * 100) + '%',   /* c1313: 12.5%가 13으로 반올림되지 않게 */")
pathlib.Path('c1313_patch.py').write_text('C1313_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
