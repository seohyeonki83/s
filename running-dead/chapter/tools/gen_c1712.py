# c1712: 군사기지 시작 연출 — 거점을 1.5초 보여 주고 내려온다 · 그동안 공장마다 병사 하나가 찍혀 나온다 (연출용 — 카메라가 내려오면 사라진다)
import io
S = io.open('c1711.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  const CH_TB_INTRO = 0.6; ", "  const CH_TB_SHOW = 1.5, CH_TB_FADE = 0.35;   // c1712: 거점을 보여 주는 시간 · 그 앞에 로딩 화면이 걷히는 시간 (초)\n  const CH_TB_INTRO = 0.6; ")
rep("to = centerOn(chB.cores.reduce((q, c) => q + c.foot.x, 0) / chB.cores.length, 0, C0.foot.z, sx, sy);\n", "to = centerOn(chB.cores.reduce((q, c) => q + c.foot.x, 0) / chB.cores.length, 0, C0.foot.z - 3.4 /* c1712: 공장 출고 문까지 잘 보이게 */, sx, sy);\n    chTbShow = { t0: performance.now(), last: performance.now(), L: chB.mk.map((M, i) => ({ M, at: CH_TB_FADE + 0.12 + i * 0.12, c: null })) };\n")
rep("panCam(0, 0, () => { chIntroSee = false;", "panCam(0, 0, () => { chTbShowEnd(); chIntroSee = false;")
rep("}, CH_TB_INTRO), 0.35);", "}, CH_TB_INTRO), CH_TB_FADE + CH_TB_SHOW);")
rep("  function chTbIntro() {", """  let chTbShow = null;
  function chTbShowTick(now) {                 // c1712: 멈춘 동안 — 공장이 덜컹거리다 하나씩 찍어 낸다. 진짜 생산(쿨타임 · 수비 병력)과는 상관없는 그림
    const U = chTbShow, dt = Math.min(0.05, Math.max(0, (now - U.last) / 1000)), t = (now - U.t0) / 1000; U.last = now;
    for (const q of U.L) { const M = q.M, work = t < q.at, u = t - q.at;
      M.g1.rotation.y += (work ? 7 : 2) * dt; M.g2.rotation.y -= (work ? 10.5 : 3) * dt; M.light.material.opacity = Math.sin(t * (work ? 14 : 4)) > 0 ? 1 : 0.15;
      M.g.position.x = M.x + (work ? rand(-0.05, 0.05) : 0); M.g.position.z = M.z + (work ? rand(-0.05, 0.05) : 0); M.glow.material.opacity = work ? 0.45 + 0.4 * Math.sin(t * 22) : u < 0.35 ? 1 : 0;
      const z0 = M.z + CH_TB_FAC_S / 2 + 0.2;
      if (!work && !q.c) { const nm = chNoMix; chNoMix = true; const c = q.c = addCitizen(M.x, z0, square(M.x, z0), U.L.indexOf(q) % 2 ? 'robot' : 'soldier'); chNoMix = nm; c.met = true; c.space = null; c.heading = null; if (c.aimGun) c.aimGun.rotation.z = -Math.PI / 2;
        for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; puff(M.x, 0.5, z0, 0xf2ead8, 0.5, 1.6, 0.6, Math.cos(a) * 2.2, 0.8, Math.sin(a) * 2.2, 0.7); } chSparks(M.x, z0, 6, 0.6, 0.6); }
      if (q.c) q.c.foot.z = q.c.pz = z0 + Math.min(2.6, u * 2.4); }   // 문에서 앞으로 걸어 나온다
    stepFx(dt);
  }
  function chTbShowEnd() {                     // 카메라가 내려왔다 — 찍혀 나온 애들을 없애고 공장을 원래대로
    const U = chTbShow; if (!U) return; chTbShow = null;
    for (const q of U.L) { q.M.g.position.x = q.M.x; q.M.g.position.z = q.M.z; q.M.glow.material.opacity = 0; const b = q.c; if (!b) continue;
      for (const o of [b.mesh, b.hpBar, b.icon, b.gauge, b.mark, b.tracer, b.tracer2]) if (o && o.parent) o.parent.remove(o); b.kind = 'gone'; const k = bodies.indexOf(b); if (k >= 0) bodies.splice(k, 1); }
  }
  function chTbIntro() {""")
rep("  function stepCamAnim(now) {\n", "  function stepCamAnim(now) {\n    if (chTbShow) chTbShowTick(now);   /* c1712 */\n")
rep("f.s.visible = chLitXZ(f.ox, f.oz);", "f.s.visible = chIntroSee /* c1712 */ || chLitXZ(f.ox, f.oz);")
io.open('c1712_patch.py', 'w', encoding='utf-8').write('C1712_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
