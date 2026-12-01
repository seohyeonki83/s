import pathlib, re
s = pathlib.Path('c809.mjs').read_text()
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

# ══ c810: 나 — 공격 거리 안에 사람(적)이 있으면 벽 · 문 · 사물 · 금고는 맨 마지막 (치던 벽도 놓고 그 사람을 친다) ══
rep("        const meLk = CHAPTER && z === me && !(go && go.sniper) ? z.meLock : null;",
"""        if (CHAPTER && z === me) { const af = hydShot ? null : chMeAdj(z); z.adjNow = !!af;   /* c810: 공격 거리 안에 사람이 있으면 벽 · 문 · 사물 · 금고는 안 친다 */
          if (af) { ob = null; sf = null; z.meLock = null; if (af.hp > 0 && !t && (!go || chDown(go) || (!go.sniper && Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) > Math.hypot(af.foot.x - z.foot.x, af.foot.z - z.foot.z) + 0.01))) go = af; } }
        const meLk = CHAPTER && z === me && !(go && go.sniper) ? z.meLock : null;""")
rep("    if (CHAPTER && z.mode === 'free' && !(z === me && touching)) chMoveHit(z, dt);", "    if (CHAPTER && z.mode === 'free' && !(z === me && (touching || z.adjNow))) chMoveHit(z, dt);   /* c810: 곁에 사람이 있으면 지나가며 치기도 안 함 */")
rep("  function chAdjFoe(z) {", """  function chMeAdj(z) {                        // c810: 내 공격 거리 안의 사람 — 체력이 남은 사람 먼저, 없으면 쓰러진 사람 (물리는 중인 사람 · 바리케이트 너머 · 다른 공간은 빼고)
    let best = null, bd = Infinity, dn = null, dd = Infinity;
    for (const c of nearIn(cCells, z.foot.x, z.foot.z, MELEE + 1.2, chAdjBuf)) {
      if (c.kind !== 'citizen' || c.dead || c.marked || !chSameSp(c.space, z.space) || (!(c.hp > 0) && !chDown(c))) continue;
      const d = Math.hypot(c.foot.x - z.foot.x, c.foot.z - z.foot.z);
      if (d > MELEE + Math.max(0, (z.r || BODY) - BODY) + Math.max(0, (c.r || BODY) - BODY) || chWallCut(z.foot.x, z.foot.z, c.foot.x, c.foot.z)) continue;
      if (c.hp > 0) { if (d < bd) { bd = d; best = c; } } else if (d < dd) { dd = d; dn = c; }
    }
    return best || dn;
  }
  function chAdjFoe(z) {""")
pathlib.Path('c810_patch.py').write_text('C810_R = ' + repr(R) + '\n')
print(len(R))
