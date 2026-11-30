import pathlib, re
s = pathlib.Path('c713.mjs').read_text()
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


# ══ c714-1: 노랑 · 주황 체력 15% 깎음 · 빨강 10% 깎음 ══
rep("      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;   // c153",
    "      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;   /* c714: 노랑 · 주황 15% 깎음 */ if (CHAPTER && (c.guard || c.attacker)) { c.hp = c.maxHp = c.maxHp * 0.85; c.hp85 = true; }   // c153")
rep("    c.vig = true; c.mesh.material.color.setHex(0xc62828); chSoftOff(c);   /* c84 */",
    "    c.vig = true; c.mesh.material.color.setHex(0xc62828); chSoftOff(c);   /* c84 */ if (CHAPTER) { const k = (c.hp85 ? 1 / 0.85 : 1) * 0.9; c.hp85 = false; c.maxHp *= k; c.hp *= k; }   /* c714: 빨강 체력 10% 깎음 (주황 15% 대신) */")
sub("    if (to === 'guard') { c.hp = c.maxHp = CH_SK * CH_E7H * GUARD_HP * 0.95 * 0.9 * 0.95 * 0.9 * 1.1 * 0.95;", "* 1.1 * 0.95;", "* 1.1 * 0.95 * 0.85;   /* c714: 노랑 15% 깎음 */")
# ══ c714-2: 샷건 경찰 (좀비 아님) — 공격력 2배 · 공격 속도 25% 줄임 (1초 → 1.33초마다) ══
rep("    const dmg = CH_DMG_PO / 5 * 1.4;   /* c640: 40% 올림 */", "    const dmg = CH_DMG_PO / 5 * 1.4 * 2;   /* c714: 2배 */   /* c640: 40% 올림 */")
sub("else if (c.sg) chShotgun(c, z); else shoot(c, z); c.atkT = HIT_EVERY * (c.sniper ? 4 : c.sg ? 1 / HIT_EVERY : 1); }", "c.sg ? 1 / HIT_EVERY :", "c.sg ? 1 / HIT_EVERY / 0.75 /* c714: 공속 25% 줄임 */ :")
# ══ c714-3: 모든 특공대 출동 (모든 난이도) — 사각 로봇 1대가 늘 같이 온다 ══
rep("      chSfMore(P.map(([, c]) => c));   /* c581 */\n", "      P[0][1].push('robot');   /* c714: 특공대마다 사각 로봇 1 */\n      chSfMore(P.map(([, c]) => c));   /* c581 */\n")
sub("if (q < 0.1) { const C1 = [S_, G_, G_, G_]; chSfMore([C1]);", "const C1 = [S_, G_, G_, G_];", "const C1 = [S_, G_, G_, G_, 'robot'];   /* c714 */")
rep("    L[0] = L[0].slice(); L[1] = L[1].slice(); chSfMore(L);   /* c581 */", "    L[0] = L[0].slice(); L[1] = L[1].slice(); L[0].push('robot');   /* c714: 특공대마다 사각 로봇 1 */ chSfMore(L);   /* c581 */")
pathlib.Path('c714_patch.py').write_text('C714_R = ' + repr(R) + '\n')
print(len(R))
