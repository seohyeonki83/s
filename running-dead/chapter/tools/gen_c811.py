import pathlib, re
s = pathlib.Path('c810.mjs').read_text()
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

# ══ c811: c810 고침 — 벽만 맨 마지막: 손 닿는 거리에 벽 말고 다른 것(적 · 쓰러진 사람 · 문 · 사물 · 금고 · 강화제 박스)이 있으면 벽은 안 친다 · 나와 동료 둘 다 (문 · 금고 · 적 사이 순위는 원래대로) ══
rep("""        if (CHAPTER && z === me) { const af = hydShot ? null : chMeAdj(z); z.adjNow = !!af;   /* c810: 공격 거리 안에 사람이 있으면 벽 · 문 · 사물 · 금고는 안 친다 */
          if (af) { ob = null; sf = null; z.meLock = null; if (af.hp > 0 && !t && (!go || chDown(go) || (!go.sniper && Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) > Math.hypot(af.foot.x - z.foot.x, af.foot.z - z.foot.z) + 0.01))) go = af; } }""",
"""        if (CHAPTER) { z.adjNow = false; const isW = (o) => !!o && o.type === 'wall', w = isW(ob) ? ob : z === me && isW(z.meLock) ? z.meLock : null;   /* c811: 벽은 손 닿는 거리 안 순위 맨 마지막 */
          if (w && !w.dead && objGap(w, z) <= chReach(z) + 0.05) {
            chNoWall = true; const o2 = nearObj(z); chNoWall = false; const o2in = o2 && o2.type !== 'wall' && objGap(o2, z) <= chReach(z) + 0.05 ? o2 : null;
            const s2 = sf || nearSafe(z), s2in = s2 && Math.hypot(s2.foot.x - z.foot.x, s2.foot.z - z.foot.z) - s2.r <= MELEE + Math.max(0, (z.r || BODY) - BODY) ? s2 : null, af = hydShot ? null : chMeAdj(z);
            if (o2in || s2in || af) { z.adjNow = true; if (ob === w) ob = o2in; if (z.meLock === w) z.meLock = null; if (s2in && !sf) sf = s2in;
              if (af && af.hp > 0 && !t && (!go || chDown(go) || (!go.sniper && Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) > Math.hypot(af.foot.x - z.foot.x, af.foot.z - z.foot.z) + 0.01))) go = af; } } }""")
rep("    if (CHAPTER && z.mode === 'free' && !(z === me && (touching || z.adjNow))) chMoveHit(z, dt);   /* c810: 곁에 사람이 있으면 지나가며 치기도 안 함 */", "    if (CHAPTER && z.mode === 'free' && !(z === me && touching) && !z.adjNow) chMoveHit(z, dt);   /* c811: 벽 대신 칠 게 곁에 있으면 지나가며 치기 안 함 */")
rep("  function nearObj(z) {\n", "  let chNoWall = false;   /* c811: 벽 빼고 찾기 */\n  function nearObj(z) {\n")
rep("      if (o.dead || o.off || o.type === 'table') continue;   // c70", "      if (o.dead || o.off || o.type === 'table' || (chNoWall && o.type === 'wall')) continue;   /* c811 */   // c70")
rep("    if (CHAPTER && z !== me && z.noT > clock) { const o = z.noV; if (!o || (!o.dead && !o.off)) {", "    if (CHAPTER && z !== me && z.noT > clock && !(chNoWall && z.noV && z.noV.type === 'wall')) { const o = z.noV; if (!o || (!o.dead && !o.off)) {")
rep("chQ5)) { if (!B.wos) continue;", "chQ5)) { if (!B.wos || chNoWall) continue;   /* c811 */")
rep("    if (CHAPTER && z !== me) { z.noV = best; z.noT = clock + 0.1 + Math.random() * 0.06; }   // c114", "    if (CHAPTER && z !== me && !chNoWall) { z.noV = best; z.noT = clock + 0.1 + Math.random() * 0.06; }   // c114")
pathlib.Path('c811_patch.py').write_text('C811_R = ' + repr(R) + '\n')
print(len(R))
