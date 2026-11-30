import pathlib
s = pathlib.Path('c658.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c659-1: 히드라인 나 — 고른 상대가 없거나(다른 좀비가 찜·덮친 사람) 쏠 수 없는 사람(쓰러진 사람 · 사거리 밖)이면 사거리 안 쏠 수 있는 산 적을 대신 노린다
rep("const adj = CHAPTER && !t && !prey ? chAdjFoe(z) : null, go = ", "let adj = CHAPTER && !t && !prey ? chAdjFoe(z) : null, go = ")
rep("const hydShot = CHAPTER && z === me && z.mut === 'hydra' && !!go && go.kind === 'citizen' && chHydCan(z, go);   /* c622 */",
    "if (CHAPTER && z === me && z.mut === 'hydra' && (!go || (go.kind === 'citizen' && !chHydCan(z, go)))) { const hb = chHydBest(z); if (hb) go = hb; }   /* c659: 멍때림 — 쏠 수 있는 적이 있으면 그 적 */\n        const hydShot = CHAPTER && z === me && z.mut === 'hydra' && !!go && go.kind === 'citizen' && chHydCan(z, go);   /* c622 */")
rep("  function hydraMe(z, c, dt) {", "  const chHydBuf = [];\n  function chHydBest(z) {                    // c659: 히드라인 나 — 사거리 안 · 공격선이 트인 산 적 가운데 가장 가까운 사람\n    const R = z.sense * 0.91 * chHydK(z); let best = null, bd = Infinity;\n    for (const c of nearIn(cCells, z.foot.x, z.foot.z, R, chHydBuf)) { if (c.kind !== 'citizen' || c.dead || !(c.hp > 0) || c.state === 'held') continue; const d = Math.hypot(c.foot.x - z.foot.x, c.foot.z - z.foot.z); if (d < bd && chHydCan(z, c)) { bd = d; best = c; } }\n    return best;\n  }\n  function hydraMe(z, c, dt) {")
# c659-2: 자폭 — 보스 차량에 뛰어들 땐 가운데가 아니라 차 겉면에 몸이 닿으면 터진다
rep("else { const tk = T.tk; B.drone = { get x() { return tk.x; }, get z() { return tk.z; }, get dead() { return tk.wreck; } }; }",
    "else { const tk = T.tk; B.drone = { tk, get x() { return tk.x; }, get z() { return tk.z; }, get dead() { return tk.wreck; } }; }   /* c659: tk = 겉면 닿기용 */")
rep("        if (d <= 0.3 + v * dt) { chBombBoom(z); return; }",
    "        if (d <= 0.3 + v * dt || (D.tk && D.tk.obj && objGap(D.tk.obj, z) - (z.r || BODY) <= 0.25 + v * dt)) { chBombBoom(z); return; }   /* c659: 보스 차량은 겉면에 닿으면 */")
pathlib.Path('c659_patch.py').write_text('C659_R = ' + repr(R) + '\n')
print(len(R))
