# c1664: 적 소개 — 소개하는 적이 지붕 · 벽에 가려 그림이 꺼져 있어도 어둠 위에 보이게 · 그새 죽거나 감염된 적은 건너뛴다
s = open('c1663.mjs').read(); R = []
def rep(o, n, k=1):
    global s
    assert s.count(o) == k, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("  let hiSaved = [], hiT0 = 0,", "  let hiSaved = [], hiObj = null, hiVis = true, hiT0 = 0,")
rep("    hiSaved = [];\n    if (obj) {", "    hiSaved = []; hiObj = obj; hiVis = obj ? obj.visible : true; if (obj) obj.visible = true;   /* c1664: 가려져서 꺼진 그림도 켠다 */\n    if (obj) {")
rep("    hiSaved = []; hiAnim = false; hiDim.visible = false;", "    if (hiObj) hiObj.visible = hiVis; hiObj = null;   /* c1664 */\n    hiSaved = []; hiAnim = false; hiDim.visible = false;")
rep("      hiOn(S ? S.bang : b ? b.mesh : null, HI_T * CH_TUT_FX);", "      if (b && b.kind) b.mesh.position.copy(b.foot).addScaledVector(UP, b.halfH || RADIUS);   /* c1664: 꺼져 있던 동안 멈춘 자리 */\n      hiOn(S ? S.bang : b ? b.mesh : null, HI_T * CH_TUT_FX);")
rep("        if (tutQueue.length) { showTut(tutQueue.shift()); return; }", "        { const q = chTutPop(); if (q) { showTut(q); return; } }")
rep("    if (tutQueue.length) { showTut(tutQueue.shift()); return; }", "    { const q = chTutPop(); if (q) { showTut(q); return; } }")
rep("  function showTut(item) {", """  function chTutPop() {                       // c1664: 다음 소개 — 기다리는 사이 죽거나 감염된 적은 건너뛴다 (다음에 볼 때 다시 소개)
    while (tutQueue.length) { const q = tutQueue.shift(), b = q.b; if (!b || !b.kind || (b.kind === 'citizen' && !b.dead && bodies.includes(b))) return q; tutSeen[q.k] = false; if (CHAPTER && CH_SV.seen) { delete CH_SV.seen[q.k]; chSave(); } }
    return null;
  }
  function showTut(item) {""")
open('c1664_patch.py', 'w').write('C1664_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
