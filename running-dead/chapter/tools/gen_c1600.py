import pathlib
s = pathlib.Path('c1599.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("    if (CHAPTER && c.tbFac && !c.tcFac /* c1576: 군사시설은 기계 — 감전된다 */) c.stunT = 0;", "    if (CHAPTER && c.tbFac && !c.tcFac /* c1576: 군사시설은 기계 — 감전된다 */) c.stunT = 0;\n    if (CHAPTER && c.tcTur) c.stunT = c.tcBossZ > 0 ? c.tcBossZ : 0;   /* c1600: 보스 터렛은 따로 감전 안 된다 — 보스 몸이 감전되면 같이 멈춘다 */")
rep("      const b = M.body; M.x = -M.ux * D; M.z = -M.uz * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);\n      for (const t of M.tur) {", "      const b = M.body; M.x = -M.ux * D; M.z = -M.uz * D; b.foot.x = M.x; b.foot.z = M.z; b.vel.set(0, 0);\n      const bz = b.stunT > 0 && b.hp > 0, liveT = live && !bz;   /* c1600: 보스가 감전되면 붙은 터렛 전부 (앞 기관포 · 지붕 · 저격) 같이 멈춘다 */\n      for (const t of M.tur) t.tcBossZ = bz ? b.stunT : 0;\n      for (const t of M.tur) {")
rep("{ chTcRoofTick1(M, t, dt, live); continue; } chTcGdOff(t); }", "{ chTcRoofTick1(M, t, dt, liveT); continue; } chTcGdOff(t); }")
rep("      chTcPtTick(M, dt, live); chTcRoofTick(M, dt, live);   /* c1531: 지붕 터렛 */\n      for (const P of M.sn) chTcPtTick(M, dt, live, P);", "      chTcPtTick(M, dt, liveT); chTcRoofTick(M, dt, liveT);   /* c1531: 지붕 터렛 */\n      for (const P of M.sn) chTcPtTick(M, dt, liveT, P);")
rep("|| c.tcGd /* c1544: 기관포 장갑도 */)) /* c1429: 공장 = 사물 — 테이저 대상 아님 */) continue;", "|| c.tcGd /* c1544: 기관포 장갑도 */ || c.tcTur /* c1600: 보스 터렛도 — 보스를 감전시키면 같이 멈춘다 */)) /* c1429: 공장 = 사물 — 테이저 대상 아님 */) continue;")
pathlib.Path('c1600_patch.py').write_text('C1600_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
