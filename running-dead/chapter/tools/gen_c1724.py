# c1724: 한계 도전 해골 표시 — 화면 안에 들어왔어도 그림자에 가려 안 보이면 화면 끝에 계속 뜬다
import io
S = io.open('c1723.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  function chLimFoes() {", """  function chEdgeIn(x, z, mx, my) {             // c1724: 화면 안인가 (chEdgeDraw와 같은 여유)
    chEdgeV.set(x, 0.8, z).project(camera); return chEdgeV.z <= 1 && Math.abs(chEdgeV.x) < mx && Math.abs(chEdgeV.y) < my;
  }
  function chLimFoes(mx, my) {""")
rep("살아 있는 웨이브 적 중 가장 가까운 한 명 */\n", "살아 있는 웨이브 적 중 가장 가까운 한 명 · c1724: 지금 눈에 안 보이는 (화면 밖이거나 그림자에 가린) 적 가운데서 고른다 */\n")
rep("if (b.limW && b.kind === 'citizen' && b.hp > 0 && !isZombie(b)) P.push([b.foot.x, b.foot.z]);", "if (b.limW && b.kind === 'citizen' && b.hp > 0 && !isZombie(b) && !(b.mesh.visible && !b.offView && chEdgeIn(b.foot.x, b.foot.z, mx, my))) P.push([b.foot.x, b.foot.z]);")
rep("if (d.limW && !d.dead) P.push([d.x, d.z]);", "if (d.limW && !d.dead && !(d.s.visible && chEdgeIn(d.x, d.z, mx, my))) P.push([d.x, d.z]);")
rep("CH_LIM ? chLimFoes() : chObjPts()", "CH_LIM ? chLimFoes(1 - m * 0.5 / cx, 1 - m * 0.5 / cy) : chObjPts()")
rep("      if (chEdgeV.z <= 1 && Math.abs(dx)", "      if (!CH_LIM /* c1724 */ && chEdgeV.z <= 1 && Math.abs(dx)")
rep("      const t = Math.min((cx - m) / Math.max(1e-6, Math.abs(dx)), (cy - m) / Math.max(1e-6, Math.abs(dy)));", "      const t = Math.min((cx - m) / Math.max(1e-6, Math.abs(dx)), (cy - (CH_LIM && dy > 0 ? 80 * dpr : m) /* c1724: 아래 무기 버튼에 안 가리게 그 위에 */) / Math.max(1e-6, Math.abs(dy)));")
io.open('c1724_patch.py', 'w', encoding='utf-8').write('C1724_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
