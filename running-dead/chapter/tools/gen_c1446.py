import pathlib
s = pathlib.Path('c1445.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("""  function chTouch(z) {                        // 지금 손 닿는 것 하나 (차·문·바리케이트 → 금고 → 둥근·네모 사물)
    const o = nearObj(z);""", """  const chTfBuf = [];
  function chTouchFoe(z) {                      // c1446: 손 닿는 적 하나 (가장 가까운) — 사람 · 로봇 · 방패 로봇(방패 판까지) 전부. 바리케이트 너머 · 다른 공간 · 쓰러진 사람은 빼고
    let best = null, bd = Infinity;
    for (const c of nearIn(cCells, z.foot.x, z.foot.z, 2.5, chTfBuf)) {
      if (c.kind !== 'citizen' || c.hp <= 0 || c.dead || c.marked || !chSameSp(c.space, z.space)) continue;
      const d = c.shR ? chTbShD(c, z.foot.x, z.foot.z) : Math.hypot(c.foot.x - z.foot.x, c.foot.z - z.foot.z);
      if (d > MELEE + Math.max(0, (c.r || 0) - BODY * CH_UK) || d >= bd || chWallCut(z.foot.x, z.foot.z, c.foot.x, c.foot.z)) continue;
      bd = d; best = c;
    }
    return best;
  }
  function chTouch(z) {                        // 지금 손 닿는 것 하나 (차·문·바리케이트 → 금고 → 둥근·네모 사물)
    if (CH_TYPEB && z !== me && chRealSlow(z)) { const e = chTouchFoe(z); if (e) return e; }   /* c1446: 타입 B — 막혀서 느려진 동료는 손 닿는 적부터 친다 (노리던 적이 방패 뒤에 있어도 앞의 방패 로봇을 친다) */
    const o = nearObj(z);""")
import pathlib; pathlib.Path('c1446_patch.py').write_text('C1446_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
