# c1721: 감전된 동안은 그 대상의 쿨타임이 전부 멈춘다 (핵 · 군수공장 · 건트럭2 · 박격포 · 탱크 · 저격수 · 나와 동료)
import io
S = io.open('c1720.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
# 핵 스킬
rep("!(c.stunT > 0 && c.cpStun) /* c1478: 기절한 핵은 스킬 쿨타임도 멈춘다 */", "!(c.stunT > 0) /* c1721: 감전 · 기절한 핵은 스킬 쿨타임도 멈춘다 */")
rep("if (A.length && A.length < chB.skA) { chB.skA = A.length;", "if (A.length && A.length < chB.skA && !A.some((q) => q.stunT > 0) /* c1721: 감전이 풀린 뒤에 고른다 */) { chB.skA = A.length;")
# 군수공장 — 이동 · 출동 · 저격 터렛
rep("    const D = CH_TC_D0 + (CH_TC_D1 - CH_TC_D0) * Math.min(1, C.T / CH_TC_MOVE), mv = live && C.T < CH_TC_MOVE, spd =", "    const spd =")
rep("      const b = M.body; M.x = -M.ux * D; M.z = -M.uz * D;", "      const b = M.body; if (live && b.stunT > 0 && b.hp > 0) M.zT = (M.zT || 0) + dt;   /* c1721: 감전된 시간만큼 이 공장만 늦다 */\n      const MT = C.T - (M.zT || 0), D = CH_TC_D0 + (CH_TC_D1 - CH_TC_D0) * Math.min(1, MT / CH_TC_MOVE), mv = live && MT < CH_TC_MOVE && !(b.stunT > 0 && b.hp > 0);\n      M.x = -M.ux * D; M.z = -M.uz * D;")
rep("if ((M.tcW -= dt) <= 0) { M.tcW += CH_TC_FCD * K;", "if (M.body.stunT > 0 && M.body.hp > 0) continue;   /* c1721: 감전 — 출동 시계도 멈춘다 */ if ((M.tcW -= dt) <= 0) { M.tcW += CH_TC_FCD * K;")
rep("    if (P.atk > 0) P.atk -= dt; ", "    if (live && P.atk > 0) P.atk -= dt; ")
# 건트럭2 전기
rep("      if ((car.zT -= dt) > 0) continue;", "      if (car.stunT > 0 || (car.zT -= dt) > 0) continue;")
# 박격포 · 탱크 — 아직 안 쏜 조준도 멈춘다
rep("if (chTcHwFly(S, dt)) C.sh2.splice(i, 1); }", "if (!S.up && o.stunT > 0) continue; /* c1721 */ if (chTcHwFly(S, dt)) C.sh2.splice(i, 1); }")
rep("const S = car.bSh[i]; if (chTcHwFly(S, dt))", "const S = car.bSh[i]; if (!S.up && car.stunT > 0) continue; /* c1721 */ if (chTcHwFly(S, dt))")
# 사람 · 로봇 — 쏘고 멈칫하던 시간 · 휘두르던 주먹
rep("    if (c.shotStop > 0) { c.shotStop -= dt;", "    if (c.shotStop > 0 && !(c.stunT > 0) /* c1721 */) { c.shotStop -= dt;")
rep("    if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); return; }", "    if (c.stunT > 0) { c.stunT -= dt; c.vel.set(0, 0); if (c.lungeT >= 0) { c.lungeT = -1; c.lungeVictim = null; } /* c1721: 휘두르던 주먹도 멈춘다 */ return; }")
# 나 · 동료
rep("if (CHAPTER && z.atkT > 0) z.atkT -= dt * (z.rage", "if (CHAPTER && z.atkT > 0 && !(z.tbStun > 0) /* c1721 */) z.atkT -= dt * (z.rage")
rep("      if (it.off) continue;                   // c21: 꺼진 도구는 멈춰 있다\n", "      if (it.off) continue;                   // c21: 꺼진 도구는 멈춰 있다\n      const zapMe = CHAPTER && me && me.tbStun > 0 && !me.tcDz;   /* c1721: 내가 감전된 동안 무기 쿨타임도 멈춘다 */\n")
rep("        const m = chAccMax(); it.acc = Math.min(m,", "        if (zapMe) continue;\n        const m = chAccMax(); it.acc = Math.min(m,")
rep("      if ((it.t += dt) >= itemReload(it.kind))", "      if (!zapMe && (it.t += dt) >= itemReload(it.kind))")
io.open('c1721_patch.py', 'w', encoding='utf-8').write('C1721_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
