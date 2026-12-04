import pathlib, re
s = pathlib.Path('c1008.mjs').read_text()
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


# ── 줄기세포: 쿨타임 50초 고정 · 강화하면 되살아날 때 내 둘레에 일반 좀비 (1단계 그냥 부활 · 2단계 3마리 · 그 뒤 단계마다 +1) ──
rep("const reviveCd = () => CHAPTER ? 60 - 6 * lvE('revive') /* c776: 60초 → 30초 */ : 120;",
    "const reviveCd = () => CHAPTER ? 50 /* c1009: 50초 고정 (강화 = 함께 되살아나는 좀비 수) · c776: 60초 → 30초 */ : 120;")
rep("  let reviveT = 0;\n  function itemsTick(dt) {",
    """  let reviveT = 0;
  let chRevN = 0;   // c1009: 되살아난 뒤 내 둘레에 만들 좀비 수 (바로 다음 itemsTick에서 만든다 — 몸 목록을 도는 중에 늘리지 않게)
  const chReviveN = (n = lv('revive')) => n >= 1 ? n + 2 : 0;   // c1009: 줄기세포 강화 — 1단계(얻은 그대로) 그냥 부활 · 2단계 3마리 · 그 뒤 단계마다 +1 (끝 8마리)
  function chReviveAllies(n) {                 // c1009: 되살아날 때 내 둘레에 일반 좀비 n마리 (체력 가득 · 보통 동료와 똑같다)
    if (!me || !isZombie(me)) return;
    const sp = me.space || null;
    for (let i = 0; i < n; i++) {
      let x = me.foot.x, z = me.foot.z, ok = false;
      for (let t = 0; t < 40 && !ok; t++) {      // 나를 둘러싼 고리 (1.3칸부터 조금씩 넓힌다) — 같은 공간 · 벽에서 떨어진 곳 · 나와 벽으로 안 막힌 곳
        const a = (i / n) * Math.PI * 2 + rand(-0.3, 0.3) + t * 0.3, r = 1.3 + t * 0.06, qx = me.foot.x + Math.cos(a) * r, qz = me.foot.z + Math.sin(a) * r;
        if ((spaceOf(qx, qz) || null) !== sp || !freeSpot(qx, qz, sp) || blocked(me.foot.x, me.foot.z, qx, qz)) continue;
        x = qx; z = qz; ok = true;
      }
      if (!ok) { const a = (i / n) * Math.PI * 2, qx = me.foot.x + Math.cos(a) * 0.5, qz = me.foot.z + Math.sin(a) * 0.5; if (!blocked(me.foot.x, me.foot.z, qx, qz)) { x = qx; z = qz; } }   // 자리가 없으면 내 바로 곁 (기생체처럼)
      const c = addCitizen(x, z, { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, ''); c.space = sp; c.met = true; c.disc = true; makeZombie(c); c.sleep = false;
      for (let k = 0; k < 8; k++) { const g = k / 8 * Math.PI * 2; puff(x, 0.3, z, 0xff5a6e, 0.25, 0.7, 0.4, Math.cos(g) * 1.6, 0.3, Math.sin(g) * 1.6, 0.85); }
    }
  }
  function itemsTick(dt) {""")
rep("reviveT = reviveCd(); me.hp = me.maxHp * reviveHp(); refreshBadges();",
    "reviveT = reviveCd(); me.hp = me.maxHp * reviveHp(); refreshBadges(); if (CHAPTER) chRevN = chReviveN();   /* c1009: 강화한 만큼 좀비와 함께 */")
rep("    if (reviveT > 0) { const p = Math.ceil(reviveT); reviveT = Math.max(0, reviveT - dt); if (Math.ceil(reviveT) !== p) refreshBadges(); }",
    "    if (reviveT > 0) { const p = Math.ceil(reviveT); reviveT = Math.max(0, reviveT - dt); if (Math.ceil(reviveT) !== p) refreshBadges(); }\n    if (chRevN > 0) { const n = chRevN; chRevN = 0; chReviveAllies(n); }   // c1009")
rep("stimT = 0; reviveT = 0; rageT = 0;", "stimT = 0; reviveT = 0; chRevN = 0;   /* c1009 */ rageT = 0;")
# 문구 — 카드 한 줄 수치 (n = 단계 × 5/6으로 들어온다)
rep("revive: ['쿨타임', (n) => `${Math.round(60 - 6 * n)}초`],",
    "revive: { get 0() { return chHas('revive') ? '좀비' : '쿨타임'; }, 1: (n) => { const L = Math.round(n * 6 / 5); return chHas('revive') ? `${L >= 1 ? L + 2 : 0}마리` : '50초'; } },   /* c1009: 쿨타임 고정 — 강화는 좀비 수 (새 카드 '쿨타임 50초' · 강화 카드 '좀비 0마리 → 3마리') */")
rep("      revive: ['되살아남', '되살아납니다. 재사용까지 1분이 걸립니다.', () => { const c = Math.round(60 - 6 * lvE('revive')), m = Math.floor(c / 60), q = c % 60; return `체력이 가득 찬 채로 되살아납니다. 다시 쓰려면 재사용까지 ${m ? m + '분' : ''}${m && q ? ' ' : ''}${q ? q + '초' : ''}${q ? '가' : '이'} 걸립니다.`; }, (n) => `쿨타임 ${Math.round(60 - 6 * (n * 5 / 6))}초`],",
    "      revive: ['되살아남', '되살아납니다. 재사용까지 50초가 걸립니다. 강화하면 좀비와 함께 되살아납니다.', '체력이 가득 찬 채로 되살아납니다. 다시 쓰려면 재사용까지 50초가 걸립니다. 강화하면 되살아날 때 내 주변에 좀비가 함께 나타납니다.', (n) => `쿨타임 50초` + (n >= 1 ? ` · 좀비 ${n + 2}마리와 함께 부활` : '')],   /* c1009: 쿨타임 50초 고정 · 강화 = 함께 되살아나는 좀비 (2단계 3마리 · 단계마다 +1) */")
pathlib.Path('c1009_patch.py').write_text('C1009_R = ' + repr(R) + '\n')
print(len(R))
