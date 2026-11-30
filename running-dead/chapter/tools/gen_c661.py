import pathlib
s = pathlib.Path('c660.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c661: 땅에 박힌 터렛 — 밀렸다 돌아오는 게 아니라 처음부터 안 움직인다: 넉백을 안 받고, 걸음 시작 전에도 제자리 (그 사이 어떤 계산에서도 박힌 자리)
rep("    if (z && z.missAt === clock) return false;   // c595", "    if (z && z.pin) return false;   /* c661: 박힌 터렛은 넉백 없음 */\n    if (z && z.missAt === clock) return false;   // c595")
rep("    for (const b of bodies) {                 // 걸음 전 자리·공간",
    "    if (CHAPTER && chRobotAny) chPinTurrets();   /* c661: 걸음 시작 전에도 박힌 자리 */\n    for (const b of bodies) {                 // 걸음 전 자리·공간")
rep("    if (CHAPTER && chRobotAny) for (const b of bodies) if (b.turret) { if (!b.pin) b.pin = [b.foot.x, b.foot.z]; b.foot.x = b.pin[0]; b.foot.z = b.pin[1]; if (b.vel) b.vel.set(0, 0); b.knockT = 0; }   /* c660: 터렛 붙박이 */",
    "    if (CHAPTER && chRobotAny) chPinTurrets();   /* c660 · c661: 터렛 붙박이 */")
rep("  function chBigCollide() {", "  function chPinTurrets() { for (const b of bodies) if (b.turret) { if (!b.pin) b.pin = [b.foot.x, b.foot.z]; b.foot.x = b.pin[0]; b.foot.z = b.pin[1]; if (b.vel) b.vel.set(0, 0); b.knockT = 0; } }   // c661: 땅에 박힌 터렛 (건트럭 터렛은 bodies에 없다)\n  function chBigCollide() {")
pathlib.Path('c661_patch.py').write_text('C661_R = ' + repr(R) + '\n')
print(len(R))
