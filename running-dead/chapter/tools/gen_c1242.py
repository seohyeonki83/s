import pathlib
s = pathlib.Path('c1241.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── 현금: 가장 가까운 돈다발에서 멈추지 않고, 이번에 뿌린 돈다발들의 한가운데(뿌린 자리)까지 밀고 들어와 꽉 뭉친다
rep("          fresh.push(cashes[cashes.length - 1]);",
    "          cashes[cashes.length - 1].cx = me.foot.x; cashes[cashes.length - 1].cz = me.foot.z;   /* c1242: 한가운데 = 뿌린 자리 */\n          fresh.push(cashes[cashes.length - 1]);")
rep("""    const s = seeCash(c, SIGHT * cashK());
    if (!s) { enterNormal(c); return; }      // 볼 수 있는 돈다발이 없으면 유혹 끝
    if (s.d < (CHAPTER ? 0.1""",
    """    const s = seeCash(c, SIGHT * cashK());
    if (!s) { enterNormal(c); return; }      // 볼 수 있는 돈다발이 없으면 유혹 끝
    if (CHAPTER && s.k.cx !== undefined && !blocked(c.foot.x, c.foot.z, s.k.cx, s.k.cz)) {   // c1242: 돈다발에서 서지 않고 한가운데까지 — 앞사람에 막혀도 계속 밀고 들어간다 (꽉 뭉친다)
      c.pickT = 0; const d = Math.hypot(s.k.cx - c.foot.x, s.k.cz - c.foot.z);
      if (d < 0.1) { c.vel.set(0, 0); return; }
      const sp = PANIC_SPEED * (c.police ? POLICE_PACE : 1) * (c.guard ? GUARD_PACE : 1) * (c.soft ? CH_SOFT_MOVE : 1) * chCashF();
      steer(c.vel, toward(c, s.k.cx, s.k.cz, sp * Math.min(1, 0.35 + d)), ACCEL * dt); return;
    }
    if (s.d < (CHAPTER ? 0.1""")
pathlib.Path('c1242_patch.py').write_text('C1242_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
