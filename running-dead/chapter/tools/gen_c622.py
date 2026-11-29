import pathlib
s = pathlib.Path('c621.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c622: 히드라로 각성한 나 — 지금 쏠 수 있는 사람(사거리 안 · 공격선이 안 막힘)이 있으면 그 사람이 맨 먼저. 문 · 벽 · 금고는 그다음
#   전: 나한테는 문 · 벽 · 금고가 사람과 같은 순위라 더 가까운 쪽을 쳤고(c186), 한 번 치기 시작한 문 · 금고는 붙잡았다(c187) — 근접 공격일 땐 맞지만, 멀리서 쏘는 히드라는 쏠 수 있는 적을 두고 문을 쏘게 됐다
#   공격선이 벽 · 닫힌 문에 막혀 못 쏘는 사람뿐이면 전과 같다 (가까운 문 · 벽을 부순다)
rep("  function hydraMe(z, c, dt) {", "  const chHydCan = (z, c) => c.hp > 0 && Math.hypot(c.foot.x - z.foot.x, c.foot.z - z.foot.z) <= z.sense * 0.91 * chHydK(z) && !fireBlocked(z.foot.x, z.foot.z, c.foot.x, c.foot.z);   // c622: 히드라인 내가 지금 쏠 수 있는 사람인가 (hydraMe와 같은 조건)\n  function hydraMe(z, c, dt) {")
rep("        if (CHAPTER && z === me && !t && go && go.kind === 'citizen' && !go.sniper) { if (!ob) {",
    "        const hydShot = CHAPTER && z === me && z.mut === 'hydra' && !!go && go.kind === 'citizen' && chHydCan(z, go);   /* c622 */\n        if (hydShot) z.meLock = null;   // 치던 문 · 금고도 놓는다\n        if (CHAPTER && z === me && !t && !hydShot && go && go.kind === 'citizen' && !go.sniper) { if (!ob) {")
pathlib.Path('c622_patch.py').write_text('C622_R = ' + repr(R) + '\n')
print(len(R))
