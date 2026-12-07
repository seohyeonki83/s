import pathlib
s = pathlib.Path('c1150.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("  function nearObj(z) {", """  function chBossAg(z, go) {                  // c1151: 보스 어그로 — 군인과 같은 순위 (저격수만 위) · 인지거리 1.2배 · 겉면부터 잰다
    if (!CHAPTER || z.space) return null;
    if (go && (go.kind !== 'citizen' || go.drone || go.sniper || chDown(go))) return null;
    const R = z.sense * 1.2; let best = null, bd = R;
    for (const T of chTanks) {
      if (T.wreck || !T.obj || T.obj.dead || T.obj.off) continue;
      if (Math.abs(T.x - z.foot.x) > R + 8 || Math.abs(T.z - z.foot.z) > R + 8) continue;
      const g = objGap(T.obj, z); if (g > bd || fireBlocked(z.foot.x, z.foot.z, T.x, T.z)) continue;
      bd = g; best = T.obj;
    }
    if (!best) return null;
    if (go && go.soldier && Math.hypot(go.foot.x - z.foot.x, go.foot.z - z.foot.z) - RADIUS < bd) return null;   // 군인과는 가까운 쪽
    return best;
  }
  function nearObj(z) {""")
rep("let ob = forced || (!t && !noObj && !(CHAPTER && go) ? nearObj(z) : null);",
    "let ob = forced || (!t && !noObj && !(CHAPTER && go) ? nearObj(z) : null);\n        const bAg = CHAPTER && !t ? chBossAg(z, go) : null; if (bAg) { ob = bAg; forced = bAg; }   /* c1151 */")
rep("if (CHAPTER && z !== me && z.phase === 'track') { if (ob && objGap(ob, z) <= chReach(z)) ob = null;",
    "if (CHAPTER && z !== me && z.phase === 'track') { if (ob && ob !== bAg && objGap(ob, z) <= chReach(z)) ob = null;")
rep("(meLk === ob || !sf || objGap(ob, z)", "(meLk === ob || ob === bAg || !sf || objGap(ob, z)")
rep("    if (!t && CHAPTER && z.objOff > clock) { allyIdle(z, dt); return; }",
    "    let bA = null; if (CHAPTER && !(t && t.hp <= 0)) { bA = chBossAg(z, t); if (bA) t = null; }   /* c1151: 보스 어그로 */\n    if (!t && !bA && CHAPTER && z.objOff > clock) { allyIdle(z, dt); return; }")
rep("      if (!t) { const ob = nearObj(z), sf = nearSafe(z); if (ob) fightObj", "      if (!t) { const ob = bA || nearObj(z), sf = nearSafe(z); if (ob) fightObj")
rep("      const ob = nearObj(z), sf = ob ? null : nearSafe(z), o = ob || sf;", "      const ob = bA || nearObj(z), sf = ob ? null : nearSafe(z), o = ob || sf;")
pathlib.Path('c1151_patch.py').write_text('C1151_R = ' + repr(R) + '\n'); print('GEN_OK')
