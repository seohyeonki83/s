import pathlib, re
s = pathlib.Path('c820.mjs').read_text()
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

# ══ c821: ① 보스 있는 동안 15초마다 오는 고정 출동 — 쉬움 군인 1 · 보통 군인 2 · 어려움 군인 1 + 사각 1
#         ② 내가 들어가 있는 건널목은 그 단계 증원(바리케이트 · 수비대 · 터렛)을 건너뛴다 (나중에 오지 않고 없어짐)
#         ③ 강화제 · 장비는 땅에 떨어지고 0.5초 뒤부터 줍는다 (자석도)
#         ④ 사각 로봇 · 고정 터렛 콜라이더 1.2배   ⑤ 보스(장갑차 · 불도저 · 건트럭) 어그로 거리 1.2배 ══
rep("teamWait.push({ comp: [G_, G_], t: 0, first: false, seg: teamSeg(), tk: true }); }   // 보스가 살아 있는 동안 15초마다 군인 2",
    "teamWait.push({ comp: CH_DIF === 'e' ? [G_] : CH_DIF === 'h' ? [G_, 'robot'] : [G_, G_] /* c821 */, t: 0, first: false, seg: teamSeg(), tk: true }); }   // 보스가 살아 있는 동안 15초마다 (c821: 쉬움 군인 1 · 보통 군인 2 · 어려움 군인 1 + 사각 1)")
rep("    for (const X of chBar.X) { if (CH_MAP.world && CH_SEC && !chSecAwake(X.cx, X.cz)) { (X.pend = X.pend || []).push(s); continue; } chBarGrowX(X, s); }",
    "    const mP = chMeBarP();   /* c821 */\n    for (const X of chBar.X) { if (X.P === mP) continue;   /* c821: 내가 들어가 있는 건널목은 이 단계 증원 없음 */ if (CH_MAP.world && CH_SEC && !chSecAwake(X.cx, X.cz)) { (X.pend = X.pend || []).push(s); continue; } chBarGrowX(X, s); }")
rep("  function chBarGrow(s) {", "  function chMeBarP() { if (!me || !isZombie(me)) return null; const o = chClass(me.foot.x, me.foot.z, chBarTmp); return o.corr >= 0 ? CH_MAP.passes2[o.corr] : null; }   /* c821: 내가 들어가 있는 건널목 */\n  function chBarGrow(s) {")
rep("chBar.tDone = true; for (const X of chBar.X) {", "chBar.tDone = true; const mP = chMeBarP(); for (const X of chBar.X) { if (X.P === mP) continue;   /* c821 */")
rep("      if (CHAPTER && isZombie(me)) {   /* c570: 자석", "      const lockP = CHAPTER && (p.kind === 'enh' || p.kind === 'eq') && p.t < 0.95;   /* c821: 떨어지고 0.5초 뒤부터 */\n      if (CHAPTER && isZombie(me) && !lockP) {   /* c570: 자석")
rep("      if (isZombie(me) && Math.hypot(me.foot.x - p.x, me.foot.z - p.z) <= PICK_R", "      if (!lockP && isZombie(me) && Math.hypot(me.foot.x - p.x, me.foot.z - p.z) <= PICK_R")
rep("c.r = BODY * 1.35 * CH_UK /* c808 */;", "c.r = BODY * 1.35 * CH_UK * 1.2 /* c821 · c808 */;")
rep("c.r = Math.max(c.r || 0, CH_TUR_EDGE * c.mesh.scale.x);", "c.r = Math.max(c.r || 0, CH_TUR_EDGE * c.mesh.scale.x * 1.2 /* c821 */);")
rep("const rim = CAR_L * CH_TK_KL / 2, R = SIGHT; let best = null, bd = R;", "const rim = CAR_L * CH_TK_KL / 2, R = SIGHT * 1.2 /* c821: 보스 어그로 1.2배 */; let best = null, bd = R;")
pathlib.Path('c821_patch.py').write_text('C821_R = ' + repr(R) + '\n')
print(len(R))
