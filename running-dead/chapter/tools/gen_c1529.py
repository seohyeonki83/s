import pathlib
s = pathlib.Path('c1528.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# 공장 이동 속도 절반 (3분 → 6분)
rep("CH_TC_MOVE = 180,", "CH_TC_MOVE = 360 /* c1529: 이동 속도 절반 (전 180) */,")
# 공장 체력 2배
rep("b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95; chTbBossBar(b);", "b.hp = b.maxHp = MY_DAMAGE * 9.5 * chObjK() * 3 * 2 * 0.95 * 2 /* c1529: 체력 2배 */; chTbBossBar(b);")
# 출구 앞 방패 로봇 없앰
rep("""
      const sx = H + 2.4, sz = sd * 2.1, [qx, qz] = chTcW(M, sx, sz), r = chTbShield(qx, qz, null); r.tcAn = M; r.tcLx = sx; r.tcLz = sz; r.shA = Math.atan2(uz, ux); chTbShPlace(r); M.shr.push(r); }   // 터렛 앞 붙박이 방패 로봇""", " }   // c1529: 터렛 앞 방패 로봇 없앰")

pathlib.Path('c1529_patch.py').write_text('C1529_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
