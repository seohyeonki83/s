import pathlib, re
s = pathlib.Path('c1009.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── 기본 난이도 5% 더 낮춤 (0.85 · 1.02 · 1.19 · 1.36) ──
sub("const CH_SK = CH_RUN ? 0.90 + 0.17 * (CH_STG - 1) : 1;", "const CH_SK = CH_RUN ? 0.90 + 0.17 * (CH_STG - 1) : 1;",
    "const CH_SK = CH_RUN ? 0.85 + 0.17 * (CH_STG - 1) : 1;   /* c1010: 5% 더 낮게 (0.85 · 1.02 · 1.19 · 1.36) */")

# ── 줄기세포: 쿨타임 2분 고정 · 되살아난 뒤 무적 (1단계 0초 · 2단계 3초 · 그 뒤 +1.5초씩) ──
rep("const reviveCd = () => CHAPTER ? 50 /* c1009:", "const reviveCd = () => CHAPTER ? 120 /* c1010: 2분 고정 · c1009:")
rep("if (CHAPTER) chRevN = chReviveN();", "if (CHAPTER) { chRevN = chReviveN(); chInvT = chReviveInv(); }   /* c1010: 무적 */")
rep("      toast('부활!');", "      toast(CHAPTER && chInvT > 0 ? `부활! 무적 ${+chInvT.toFixed(1)}초` : '부활!');   /* c1010 */")
rep("    if (z === me && owned.revive && reviveT <= 0) {", "    if (CHAPTER && z === me && chInvT > 0) { me.hp = Math.max(me.hp, 1); me.knockDie = false; return; }   // c1010: 무적 중엔 안 죽는다\n    if (z === me && owned.revive && reviveT <= 0) {")
rep("    if (v.madIn > 0) dmg = 0;", "    if (v.madIn > 0) dmg = 0;\n    if (CHAPTER && v === me && chInvT > 0) dmg = 0;   // c1010: 부활 무적 — 맞기는 맞되 피해 0")
rep("if (isZombie(b)) { b.hp = Math.max(0, b.hp - dmg); if (b.hp <= 0) b.knockDie = true; }   // 좀비는 죽으면 날아가서",
    "if (isZombie(b)) { b.hp = Math.max(0, b.hp - (b === me && chInvT > 0 ? 0 /* c1010 */ : dmg)); if (b.hp <= 0) b.knockDie = true; }   // 좀비는 죽으면 날아가서")
rep("if (isZombie(b)) { b.hp = Math.max(0, b.hp - dmg); if (b.hp <= 0) b.knockDie = true; }   // 좀비는 죽으면 밀려가서",
    "if (isZombie(b)) { b.hp = Math.max(0, b.hp - (b === me && chInvT > 0 ? 0 /* c1010 */ : dmg)); if (b.hp <= 0) b.knockDie = true; }   // 좀비는 죽으면 밀려가서")
rep("  let chRevN = 0;", "  let chInvT = 0;   // c1010: 부활 무적 남은 시간\n  const chReviveInv = (n = lv('revive')) => n >= 1 ? 3 + 1.5 * (n - 1) : 0;   // 1단계 0초 · 2단계 3초 · 그 뒤 +1.5초씩 (끝 10.5초)\n  let chRevN = 0;")
rep("    if (chRevN > 0) { const n = chRevN; chRevN = 0; chReviveAllies(n); }", "    if (chInvT > 0) chInvT = Math.max(0, chInvT - dt);   // c1010\n    if (chRevN > 0) { const n = chRevN; chRevN = 0; chReviveAllies(n); }")
rep("reviveT = 0; chRevN = 0;", "reviveT = 0; chRevN = 0; chInvT = 0;")

# ── 좀비 자리: 벽 · 공간 안 가리고 나를 둘러싼 가장 가까운 빈자리 (맵 밖만 아니면 된다) ──
a = s.index("      let x = me.foot.x, z = me.foot.z, ok = false;\n"); b = s.index("      const c = addCitizen(x, z, { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 }, ''); c.space = sp; c.met = true; c.disc = true; makeZombie(c); c.sleep = false;")
old = s[a:b]
new = """      let x = me.foot.x, z = me.foot.z, ok = false, qs = sp;   // c1010: 벽 너머 · 다른 공간이어도 된다 — 맵 안 · 벽에 안 낀 곳 · 다른 몸과 안 겹치는 가장 가까운 자리
      const a0 = (i / n) * Math.PI * 2;
      for (let t = 0; t < 60 && !ok; t++) { const r = 1.3 + t * 0.35;
        for (let k = 0; k < 13 && !ok; k++) { const a = a0 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * Math.min(0.26, 0.9 / r), qx = me.foot.x + Math.cos(a) * r, qz = me.foot.z + Math.sin(a) * r;
          if (qx < MM.x0 + 1 || qx > MM.x1 - 1 || qz < MM.z0 + 1 || qz > MM.z1 - 1) continue;
          const q = spaceOf(qx, qz) || null; if (!freeSpot(qx, qz, q)) continue;
          let hit = false; for (const o of bodies) if (!o.dead && o.foot && Math.abs(o.foot.x - qx) < 0.85 && Math.abs(o.foot.z - qz) < 0.85 && Math.hypot(o.foot.x - qx, o.foot.z - qz) < 0.85) { hit = true; break; }
          if (hit) continue;
          x = qx; z = qz; qs = q; ok = true; } }
"""
rep(old, new)
rep("c.space = sp; c.met = true; c.disc = true; makeZombie(c); c.sleep = false;", "c.space = qs; c.met = true; c.disc = true; makeZombie(c); c.sleep = false; c.revA = true;")

# ── 서브 미션 '동료 모으기'는 부활로 생긴 좀비를 안 센다 ──
rep("(${Math.max(0, zombies.length - 1)}/${al})", "(${chMisAllyN()}/${al})")
rep("Math.min(N, Math.max(0, zombies.length - 1))", "Math.min(N, chMisAllyN())")
rep("zombies.length - 1 >= chMisAlly(", "chMisAllyN() >= chMisAlly(")
rep("  function chReviveAllies(n) {", "  function chMisAllyN() { let n = 0; for (const z of zombies) if (z !== me && !z.revA) n++; return n; }   // c1010: 서브 미션에 세는 동료 (부활 좀비 빼고)\n  function chReviveAllies(n) {")
# ── 글 ──
rep("revive: { get 0() { return chHas('revive') ? '좀비' : '쿨타임'; }, 1: (n) => { const L = Math.round(n * 6 / 5); return chHas('revive') ? `${L >= 1 ? L + 2 : 0}마리` : '50초'; } },",
    "revive: { get 0() { return chHas('revive') ? '좀비' : '쿨타임'; }, 1: (n) => { const L = Math.round(n * 6 / 5); return chHas('revive') ? `${L >= 1 ? L + 2 : 0}마리` : '2분'; } },")
rep("revive: ['되살아남', '되살아납니다. 재사용까지 50초가 걸립니다. 강화하면 좀비와 함께 되살아납니다.', '체력이 가득 찬 채로 되살아납니다. 다시 쓰려면 재사용까지 50초가 걸립니다. 강화하면 되살아날 때 내 주변에 좀비가 함께 나타납니다.', (n) => `쿨타임 50초` + (n >= 1 ? ` · 좀비 ${n + 2}마리와 함께 부활` : '')],",
    "revive: ['되살아남', '되살아납니다. 재사용까지 2분이 걸립니다. 강화하면 좀비와 함께 되살아나고 잠시 무적이 됩니다.', '체력이 가득 찬 채로 되살아납니다. 다시 쓰려면 재사용까지 2분이 걸립니다. 강화하면 되살아날 때 내 주변에 좀비가 함께 나타나고, 잠시 동안 피해를 입지 않습니다.', (n) => `쿨타임 2분` + (n >= 1 ? ` · 좀비 ${n + 2}마리 · 무적 ${3 + 1.5 * (n - 1)}초` : '')],")

pathlib.Path('c1010_patch.py').write_text('C1010_R = ' + repr(R) + '\n')
print(len(R))
