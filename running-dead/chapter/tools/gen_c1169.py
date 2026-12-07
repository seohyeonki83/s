import pathlib
s = pathlib.Path('c1168.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("  function chDispCop(c) { }", """  let chRbT = 0, chRbOn = false;   /* c1169 */
  function chRoboDisp(dt) {                   // c1169: 동료 30마리 이상이면 군사 로봇 1대 출동 — 30마리 되는 순간 바로 · 그 뒤 25초마다 · 30 아래면 쿨타임 멈춤 (보통 · 어려움)
    const an = chMisAllyN(); if (!isZombie(me) || an < 30) return;
    const cd = an >= 40 ? 15 : 25;   // 40마리 이상이면 15초
    if (!chRbOn) { chRbOn = true; chRbT = 0; }
    if (chRbT > cd) chRbT = cd;
    if ((chRbT -= dt) > 0) return;
    chRbT = cd;
    const site = lastIncident ? lastIncident.clone() : new THREE.Vector2(me.foot.x, me.foot.z), q = chEdgeSpot(chZoneAt(me.foot.x, me.foot.z));
    const nm = chNoMix; chNoMix = true; const c = addCitizen(q.x, q.z, null, 'soldier'); chNoMix = nm; chMakeRobot(c);
    c.calls.push(site.clone()); c.met = true; c.disp = true;
  }
  function chDispCop(c) { }""")
rep("    if (CH_RUN && chSf.bossOut && !chBossAlive()) return;   // c650: 보스가 죽은 뒤로는 출동 없음\n", "    if (CH_RUN && chSf.bossOut && !chBossAlive()) return;   // c650: 보스가 죽은 뒤로는 출동 없음\n    if (CH_RUN && CH_DIF !== 'e') chRoboDisp(dt);   /* c1169 */\n")
pathlib.Path('c1169_patch.py').write_text('C1169_R = ' + repr(R) + '\n'); print('GEN_OK')
