# c1662: 박격포 피해가 적끼리도 · 타입 E 출동 배수 없앰 (타입 A와 같게)
s = open('c1661.mjs').read(); R = []
def rep(o, n, k=1):
    global s
    assert s.count(o) == k, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
# 출동 — 타입 A 그대로
rep(" disp: [1, 1, 2] /* c1660: 1 · 1 · 2 · c1659: 출동마다 이 순서로 되풀이 */,", "")
rep("  const chTeDn = {};\n", "")
i = s.index("  function chTeDispN(kind)"); rep(s[i:s.index("\n", i) + 1], "")
i = s.index("if (CH_TYPEE && sg && n > 0 && !chTeRe)"); j = s.index("/* c1240: sg = 진압 로봇 */", i); rep(s[i:j], "")
rep("for (const k in chTeDn) delete chTeDn[k]; /* c1659 */ ", "")
i = s.index("    if (CH_TYPEE && !more) for (let k = chTeDispN('car')"); j = s.index("// 사수 경찰차 1대", i); rep(s[i:j], "    ")
rep("chGuardCar(B, more)", "chGuardCar(B)")
rep("for (let te = CH_TYPEE ? chTeDispN('cop') : 1 /* c1642: 타입 E — 같은 출동이 한 번 더 (팀이 하나 더 · 팀마다 다른 자리) */; te > 0; te--) for (let left = n;", "for (let left = n;")
rep("  let chTeRe = false;", "")
# 박격포 — 적끼리도 같은 피해
rep("  function chTcHwHit(S) {", """  const chTcHwK = (u) => u <= 0.25 ? 1 : u <= 0.5 ? 0.7 : u <= 0.75 ? 0.3 : 0.05;
  function chTcHwMate(A, r, dm) {               // c1662: 박격포 포탄 · 불길 — 제 편(사람 · 로봇 · 드론 · 보스 차량 · 군 차량)도 좀비와 같은 피해 (공장 · 붙박이 터렛은 건물이라 뺀다). dm(u) = 가운데에서 u만큼 떨어진 곳의 피해
    const x = A.foot.x, z = A.foot.z;
    for (const b of bodies.slice()) { if (b.kind !== 'citizen' || b.fixed || b.turret || b.tbFac || b.gtCar || !(b.hp > 0)) continue; const d = Math.hypot(b.foot.x - x, b.foot.z - z); if (d > r) continue; b.sleep = false; chConfHit(A, b, dm(d / r)); }
    const K = CH_EMUL * CH_E7 * CH_SK;
    for (const q of chDrones.slice()) { if (q.dead || q.mad) continue; const d = Math.hypot(q.x - x, q.z - z); if (d <= r) chDroneDmg(q, dm(d / r) * K); }
    for (const c of cars.slice()) { const o = c.obj; if (!o || c.wreck || o.dead || !chMach(o)) continue; const d = Math.max(0, Math.hypot(c.x - x, c.z - z) - CAR_W * ck(c) / 2); if (d > r) continue; o.hp = Math.max(0, o.hp - dm(d / r) * K); if (o.hp <= 0) breakObj(o); }
  }
  function chTcHwHit(S) {""")
rep("const u = d / r, k = u <= 0.25 ? 1 : u <= 0.5 ? 0.7 : u <= 0.75 ? 0.3 : 0.05, dm = CH_DMG_SN * 0.97 * 0.9 * 2 /* c1601: 곡사포 포탄 피해 2배 */ * k;", "const dm = D0 * chTcHwK(d / r);")
rep("KR = me.sense * CH_TC_HW_KR, A = {", "KR = me.sense * CH_TC_HW_KR, D0 = CH_DMG_SN * 0.97 * 0.9 * 2 /* c1601: 곡사포 포탄 피해 2배 */, A = {")
rep("    for (const b of bodies.slice()) { if (b.sleep || b.fixed || b.turret || b.tbFac || b.gtCar || !(b.hp > 0 || b === me)", "    chTcHwMate(A, r, (u) => D0 * chTcHwK(u));   /* c1662 */\n    for (const b of bodies.slice()) { if (b.sleep || b.fixed || b.turret || b.tbFac || b.gtCar || !(b.hp > 0 || b === me)")
rep("hp: 1, tcFire: true };\n", "hp: 1, tcFire: true }; chTcHwMate(A, F.r, () => CH_TC_FZ_DMG);   /* c1662 */\n")
open('c1662_patch.py', 'w').write('C1662_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
