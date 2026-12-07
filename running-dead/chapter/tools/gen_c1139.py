import pathlib
s = pathlib.Path('c1138.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:80], s.count(a))
    R.append((a, b))
# 버티기 개수 + 공용 넉백
A = "  function chKbAbs(z) {"
rep(A, """  function chKbN(z) {                          // c1139: 넉백 깎는 개수 (저격수 넉백 = 10 기준) — 방탄복 1개마다 1 · 덩치 2.5 · 괴물 덩치는 빨간 별마다 더 · 자폭하러 가는 동료 2
    if (CH_ET && z === me) return 1e9;
    let n = z === me && owned.vest ? Math.max(1, Math.min(5, lv('vest'))) : 0;
    if (z.mut === 'armor') { n += 2.5; const B = chMB(z); if (B && B.id === 'monster') n += B.r / 2; }
    if (z.bombing) n += 2;
    return n;
  }
  function chKnock(z, sx, sz, k) {             // c1139: 넉백 k (저격수 10) − 깎는 개수 = 남은 넉백. 거리 · 시간 둘 다 남은 넉백에 비례. 0 이하면 안 밀리고 덮치기도 안 끊긴다
    if (!z || z.hp <= 0 || z.mode === 'bite') return false;
    const r = k - chKbN(z); if (r <= 0.001) return false;
    const T = ARMOR_KT * r / 10, D = SNIPER_KD * r / 10, V = D * 4 / (1 - Math.exp(-4 * T));
    if (z.mode === 'pounce') stopPounce(z);
    return giveKnock(z, z.foot.x - sx, z.foot.z - sz, V, T);
  }
""" + A)
# 진압 로봇 3 (넉백 부채꼴 · 거리 안에서는 일정)
i = s.index("      const D = (ex * ux + ez * uz) / e < SG_KB_CS"); j = s.index("\n", s.index("giveKnock(t, ex, ez, V, T); }", i)) 
old = s[i:j]; assert s.count(old) == 1
R.append((old, "      if (CHAPTER && (ex * ux + ez * uz) / e >= SG_KB_CS && e <= R * 0.6) chKnock(t, c.foot.x, c.foot.z, 3);   /* c1139: 진압 로봇 넉백 3 (넉백 부채꼴 · 맞는 거리 0.6 안) */"))
# 저격수 10
rep("    if (CHAPTER ? chKbAbs(z) >= SNIPER_KD - 0.001 : z === me && absorbAmt() >= SNIPER_KD - 0.001) return;   // v505: 흡수복이 다 막으면 덮치기도 안 끊긴다\n",
    "    if (CHAPTER) { chKnock(z, c.foot.x, c.foot.z, 10); return; }   // c1139: 저격수 넉백 10\n    if (z === me && absorbAmt() >= SNIPER_KD - 0.001) return;   // v505: 흡수복이 다 막으면 덮치기도 안 끊긴다\n")
# 군인 계열: 군인 · 사각 로봇 1 · 건트럭 · 기지 수호 로봇 2 · 교차로 터렛 없음
rep("""      if (c.burstN !== 3) return;
      const T = ARMOR_KT * 3 / 12, D = SNIPER_KD * 3 / 12, V = D * 4 / (1 - Math.exp(-4 * T));
      if (chKbAbs(z) >= D - 0.001) return;   /* c436 */
      if (z.mode === 'pounce') stopPounce(z);
      giveKnock(z, z.foot.x - c.foot.x, z.foot.z - c.foot.z, V, T);
      return;""", """      if (c.burstN !== 3) return;
      const k = c.gtCar || c.bBoss ? 2 : c.turret ? 0 : 1;   // c1139: 군인 · 사각 로봇 1 · 건트럭 · 기지 수호 로봇 2 · 교차로 터렛 없음
      if (k) chKnock(z, c.foot.x, c.foot.z, k);
      return;""")
# 경찰 2
rep("    else if (CHAPTER && c.police && !c.military && isZombie(z) && z.hp > 0 && z.mode !== 'bite' && !(chKbAbs(z) >= SNIPER_KD * 3 / 12 - 0.001)   /* c436 */) {   // c41",
    "    else if (CHAPTER && c.police && !c.military && isZombie(z)) { chKnock(z, c.foot.x, c.foot.z, 2); }   /* c1139: 경찰 넉백 2 */\n    else if (false) {   // c41")
# 빨강 1
rep("    if (CHAPTER && a && a.vig && isZombie(v) && v.mode !== 'bite' && !(chKbAbs(v) >= SNIPER_KD * 2 / 12 - 0.001)   /* c436 */) {   // c39: 자경단 몽둥이 — 밀림 1",
    "    if (CHAPTER && a && a.vig && isZombie(v)) chKnock(v, a.foot.x, a.foot.z, 1);   /* c1139: 빨강 몽둥이 넉백 1 */\n    if (false) {   // c39: 자경단 몽둥이 — 밀림 1")
# 장갑차 2
rep("""    const T = ARMOR_KT * 6 / 12, D = SNIPER_KD * 6 / 12, V = D * 4 / (1 - Math.exp(-4 * T));
    if (chKbAbs(v) >= D - 0.001) return;   /* c436 */""", """    if (CHAPTER) { chKnock(v, car.x, car.z, 2); return; }   // c1139: 보스 넉백 2
    const T = ARMOR_KT * 6 / 12, D = SNIPER_KD * 6 / 12, V = D * 4 / (1 - Math.exp(-4 * T));
    if (chKbAbs(v) >= D - 0.001) return;   /* c436 */""")
rep("""        const T = ARMOR_KT * 3 / 12, D = SNIPER_KD * 3 / 12, V = D * 4 / (1 - Math.exp(-4 * T));
        if (!(chKbAbs(hit) >= D - 0.001)) {""", """        if (CHAPTER) chKnock(hit, car.x, car.z, 2);   // c1139: 장갑차 기관포 넉백 2
        const T = ARMOR_KT * 3 / 12, D = SNIPER_KD * 3 / 12, V = D * 4 / (1 - Math.exp(-4 * T));
        if (!CHAPTER && !(chKbAbs(hit) >= D - 0.001)) {""")
pathlib.Path('c1139_patch.py').write_text('C1139_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
