# c1723: 군수공장이 터지면 조종하던 훈련병 4명이 안에서 튀어나온다 (마지막 공장은 빼고)
import io
S = io.open('c1722.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("else { chTcDrop2(M.x, M.z); /* c1595", "else { chTcCrew(M); /* c1723 */ chTcDrop2(M.x, M.z); /* c1595")
rep("  function chTcFacGone(M) {", """  const CH_TC_CREW = 4, CH_TC_CREW_KB = 16;   // c1723: 공장을 조종하던 훈련병 — 몇 명 · 튀어나가는 세기 (저격수 넉백 10 기준)
  function chTcCrew(M) {                        // c1723: 공장이 터지면 안에서 사방으로 튀어나와 바로 나에게 온다
    const a0 = Math.random() * Math.PI * 2;
    for (let i = 0; i < CH_TC_CREW; i++) { const a = a0 + i / CH_TC_CREW * Math.PI * 2 + rand(-0.25, 0.25), c = chTcTrainee(M.x + Math.cos(a) * 0.7, M.z + Math.sin(a) * 0.7); c.met = true; c.sleep = false; c.mopHunt = true; chKnock(c, M.x, M.z, CH_TC_CREW_KB); }
  }
  function chTcFacGone(M) {""")
# 터렛 총알 선 · 총구 불꽃 — 몸통 위에, 총구 끝에서
rep("  function muzzleFlash(c, tx, tz) {", """  const CH_TR_RO = UI - 0.7, chTurS = new THREE.Vector3(), chTurE = new THREE.Vector3(), chTurX = new THREE.Vector3(1, 0, 0);   // c1723: 터렛 총알 선은 모든 몸 위에
  function chTurTip(c, ux, uz, v) {             // c1723: 터렛 총구 끝 — 지붕에 누운 터렛은 바닥 높이, 서 있는 터렛은 몸 높이
    const flat = c.tcG || c.gtCar, k = c.tcG ? 0.85 * c.tcG.G2.matrixWorld.getMaxScaleOnAxis() : c.gtCar ? 0.6 : 0.7;
    v.set(c.foot.x + ux * k, flat ? 0.1 : 0, c.foot.z + uz * k); if (!flat) v.addScaledVector(UP, RADIUS); return v;
  }
  function chTurLine(c, tr) {                   // c1723: 총구 끝 → 맞은 몸 가운데
    const p = c.shotAt.foot, dx = p.x - c.foot.x, dz = p.z - c.foot.z, l = Math.hypot(dx, dz) || 1e-3; chTurTip(c, dx / l, dz / l, chTurS);
    chTurE.set(p.x, 0, p.z).addScaledVector(UP, RADIUS).sub(chTurS); const L = chTurE.length() || 1e-3; tr.renderOrder = CH_TR_RO;
    tr.position.copy(chTurS).addScaledVector(chTurE, 0.5); tr.quaternion.setFromUnitVectors(chTurX, chTurE.normalize()); tr.scale.set(L, 1, 1);
  }
  function muzzleFlash(c, tx, tz) {""")
rep("    f1.s.material.map = flashTex; f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true;\n    c.recoilT = 0;", "    f1.s.material.map = flashTex; if (c.tcG) chTurTip(c, ux, uz, f1.s.position); else f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true;\n    c.recoilT = 0;")
rep("      f1.s.material.map = flashTex; f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true; }", "      f1.s.material.map = flashTex; if (c.tcG) chTurTip(c, ux, uz, f1.s.position); else if (CHAPTER && c.tcHalf) f1.s.position.y = 0.1; else f1.s.position.addScaledVector(UP, RADIUS); f1.s.renderOrder = UI - 0.5; f1.s.material.opacity = 0.7; f1.peak = true; f1.blink = true; }")
rep("      b.tracer.material.opacity = 1 - b.shotT / SHOT_FLASH;\n", "      if (CHAPTER && b.turret) chTurLine(b, b.tracer);   /* c1723 */\n      b.tracer.material.opacity = 1 - b.shotT / SHOT_FLASH;\n")
S0 = "    const p = t.shotAt.foot, ex = p.x - t.foot.x, ez = p.z - t.foot.z, L = Math.hypot(ex, ez) || 1e-3;\n    tr.position.set(t.foot.x + ex / 2, 0, t.foot.z + ez / 2).addScaledVector(UP, RADIUS); tr.rotation.y = -Math.atan2(ez, ex); tr.scale.set(L, 1, 1);\n"
rep(S0 + "    tr.material.opacity = 1 - t.shotT / SHOT_FLASH; if (", "    chTurLine(t, tr);   /* c1723 */\n    tr.material.opacity = 1 - t.shotT / SHOT_FLASH; if (")
rep(S0, "    chTurLine(t, tr);   /* c1723 */\n")
rep("P.tr = mkT(0xffe14d, -0.5); P.tr2 = mkT(0xff2a2a, -0.505);", "P.tr = mkT(0xffe14d, UI - 0.7); P.tr2 = mkT(0xff2a2a, UI - 0.71);   /* c1723: 몸통 위로 */")
rep("car.tracer.renderOrder = -0.5;", "car.tracer.renderOrder = UI - 0.7;   /* c1723: 차 위로 */")
# 육상선수 — 근접 회피 10 → 20%
rep("  const chShoeK = () =>", "  const CH_SHOE_EVA = 0.2;   // c1723: 육상선수 — 적의 근접 공격 회피\n  const chShoeK = () =>")
rep("chChr.has('shoes') && Math.random() < 0.1)", "chChr.has('shoes') && Math.random() < CH_SHOE_EVA)")
rep("근접 공격 10% 회피", "근접 공격 20% 회피")
rep("근접 공격을 10% 확률로 회피합니다", "근접 공격을 20% 확률로 회피합니다")
io.open('c1723_patch.py', 'w', encoding='utf-8').write('C1723_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
