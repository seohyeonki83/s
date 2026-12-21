import pathlib
s = pathlib.Path('c1614.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("let sf = !t && !noObj && !(CHAPTER && go) ? nearSafe(z) : null;", "let sf = (CHAPTER ? !(go && (go.drone || go.sniper || chDown(go))) /* c1615: 보물상자 · 강화제 박스 = 적과 같은 순위 (공격 거리 안이면 더 가까운 쪽) */ : !t && !noObj) ? nearSafe(z) : null;")
rep("else if (sf && (meLk === sf || !go || Math.hypot(sf.foot.x - z.foot.x, sf.foot.z - z.foot.z) - (CHAPTER && z === me ? sf.r : 0) < Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) - (CHAPTER && z === me ? RADIUS : 0)))",
    "else if (sf && (meLk === sf || !go || Math.hypot(sf.foot.x - z.foot.x, sf.foot.z - z.foot.z) - (CHAPTER ? sf.r : 0) /* c1615: 동료도 겉면까지 */ < Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) - (CHAPTER ? RADIUS : 0)))")
rep("    if (!t && !bA && CHAPTER && z.objOff > clock) { allyIdle(z, dt); return; }",
    "    let sfP = null; if (CHAPTER && t && !bA && t.kind === 'citizen' && t.hp > 0 && !t.sniper) { const sf = nearSafe(z); if (sf && Math.hypot(sf.foot.x - z.foot.x, sf.foot.z - z.foot.z) - sf.r < bd - (t.r || BODY)) { sfP = sf; t = null; } }   /* c1615: 변이 동료도 — 보물상자 · 강화제 박스가 적보다 가까우면 그것 */\n    if (!t && !bA && !sfP && CHAPTER && z.objOff > clock) { allyIdle(z, dt); return; }")
rep("if (!t) { const ob = bA || nearObj(z), sf = nearSafe(z); if (ob) fightObj", "if (!t) { const ob = sfP ? null : bA || nearObj(z), sf = sfP || nearSafe(z); if (ob) fightObj")
rep("const ob = bA || nearObj(z), sf = ob ? null : nearSafe(z), o = ob || sf;", "const ob = sfP ? null : bA || nearObj(z), sf = ob ? null : sfP || nearSafe(z), o = ob || sf;")
pathlib.Path('c1615_patch.py').write_text('C1615_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
