import pathlib
s = pathlib.Path('c696.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
# c697: 체력이 다한 적 — 공격 속도 5분의 1 (이동 속도는 반 그대로)
rep("  function chDownK(b) {", "  function chDownA(b) { return CHAPTER && b.kind === 'citizen' && b.maxHp > 0 && b.hp <= 0 ? 0.2 : 1; }   // c697: 체력이 다한 적 — 공격 속도 5분의 1\n  function chDownK(b) {")
rep("c.atkT -= dt * (c.goo && !CHAPTER ? 0.56 : 1) * chDownK(c);", "c.atkT -= dt * (c.goo && !CHAPTER ? 0.56 : 1) * chDownA(c);", 4)
rep("-dt * (c.goo && !CHAPTER ? 0.56 : 1) * chDownK(c) : 0", "-dt * (c.goo && !CHAPTER ? 0.56 : 1) * chDownA(c) : 0")
rep("    if (c.atkT > 0) c.atkT -= dt * chDownK(c);", "    if (c.atkT > 0) c.atkT -= dt * chDownA(c);")
pathlib.Path('c697_patch.py').write_text('C697_R = ' + repr(R) + '\n'); print(len(R))
