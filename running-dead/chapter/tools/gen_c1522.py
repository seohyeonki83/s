import pathlib
s = pathlib.Path('c1521.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 나에게 오는 적(타입 C 출동 · 잔당 · 한계 도전) — 오다가 사거리 안에 좀비(나 · 동료)가 들어오면 멈춰서 싸운다 · 걸으면서 쏘지 않는다 · 상대가 없어지면 다시 나에게로
rep("      if (c.state !== 'normal') c.state = 'normal'; toward(c, me.foot.x, me.foot.z, chLimFar(c, c.foot.x, c.foot.z) ? me.speed : copSpeed(c));",
    "      if (c.state !== 'normal') c.state = 'normal';\n"
    "      const fz = chMopFoe(c); if (fz) enterFight(c, fz, true);   /* c1522: 사거리 안 좀비 — 멈춰서 싸운다 (다음 틱부터 싸움 · 상대가 없어지면 다시 나에게로) */\n"
    "      else toward(c, me.foot.x, me.foot.z, chLimFar(c, c.foot.x, c.foot.z) ? me.speed : copSpeed(c));")
rep("  function updateCitizen(c, dt) {",
    "  function chMopFoe(c) {   /* c1522: 나에게 오는 적이 멈춰서 상대할 좀비 — 총 쏘는 적은 제 사거리 (보이는 것만) · 때리는 적은 인지거리 */\n"
    "    if (c.police) { const r = (c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight) * (c.sg ? 0.5 * 0.85 * 0.85 * 2 / 3 * 1.125 : 1); return chSnPick(c, nearestZombie(c, r, true), r); }\n"
    "    if (c.attacker || c.vig || c.guard) return nearestZombie(c, c.sense, true);\n"
    "    return null;\n  }\n"
    "  function updateCitizen(c, dt) {")
rep("if (c.military && c.state !== 'fight' && c.state !== 'evade' && c.state !== 'lured' && !c.conf /* c1088 */) moveShoot(c, dt, true);",
    "if (c.military && c.state !== 'fight' && c.state !== 'evade' && c.state !== 'lured' && !c.conf /* c1088 */ && !(CHAPTER && c.mopHunt && isZombie(me) && c.state === 'normal' && !c.tbLd) /* c1522: 나에게 오는 적은 걸으면서 안 쏜다 (멈춰서 쏜다) */) moveShoot(c, dt, true);")

pathlib.Path('c1522_patch.py').write_text('C1522_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
