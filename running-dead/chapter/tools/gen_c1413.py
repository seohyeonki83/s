import pathlib
s = pathlib.Path('c1412.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    if (isZombie(me)) { let da = Math.atan2(dz, dx) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-3.5 * dt, Math.min(3.5 * dt, da)); }\n    if (!isZombie(me) || d <= R * CH_TB_LD_RG)",
    "    if (isZombie(me)) { const fa = chTbLdFace(c, R * CH_TB_LD_RG); let da = (fa === null ? Math.atan2(dz, dx) : fa) - c.shA; da = Math.atan2(Math.sin(da), Math.cos(da)); c.shA += Math.max(-3.5 * dt, Math.min(3.5 * dt, da)); }   /* c1413: 사거리 안에 좀비가 있으면 머릿수가 가장 많은 쪽 · 없으면 전처럼 타겟 */\n    if (!isZombie(me) || d <= R * CH_TB_LD_RG)")
rep("  function chTbLdMove(c, dt) {", """  const CH_TB_LD_SEC = Math.PI / 4;               // c1413: 방향 점수 — 바라보는 쪽 ±45도 (90도 부채꼴) 안 좀비 수
  function chTbLdFace(c, RG) {                  // c1413: 사거리 안 좀비들로 방향 점수를 매긴다 — 좀비 하나하나의 방향마다 ±45도 안 머릿수를 세고, 가장 많은 쪽 무리의 가운데를 본다 (거리는 안 따진다). 지금 보는 쪽보다 점수가 높아야만 돈다 (같으면 그대로 — 뒤에 하나 붙었다고 빙글빙글 안 돈다)
    const A = []; for (const z of zombies) { if (!isZombie(z) || (z !== me && !(z.hp > 0))) continue; const x = z.foot.x - c.foot.x, y = z.foot.z - c.foot.z; if (Math.hypot(x, y) <= RG) A.push([Math.atan2(y, x), x, y]); }
    if (!A.length) return null;
    const sec = (a0) => { let n = 0, sx = 0, sy = 0; for (const q of A) { const e = Math.atan2(Math.sin(q[0] - a0), Math.cos(q[0] - a0)); if (Math.abs(e) <= CH_TB_LD_SEC) { n++; sx += q[1]; sy += q[2]; } } return [n, sx, sy]; };
    let B = sec(c.shA); for (const q of A) { const S = sec(q[0]); if (S[0] > B[0]) B = S; }
    return B[0] ? Math.atan2(B[2], B[1]) : c.shA;
  }
  function chTbLdMove(c, dt) {""")
import pathlib; pathlib.Path('c1413_patch.py').write_text('C1413_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
