import pathlib
s = pathlib.Path('c659.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c660-1: 서브 미션 특성 포인트 = 난이도별 (쉬움 1 · 보통 2 · 어려움 3) — 기록에서 다시 세므로 이미 받은 것도 새 값으로
rep("const chTpSub = (n) => CH_TP_SUB * (+n || 1);", "const chTpSub = (n, d = CH_DIF) => CH_TP_SUB * ({ e: 1, n: 2, h: 3 }[d] || 1);   /* c660: 난이도별 쉬움 1 · 보통 2 · 어려움 3 */")
rep(".reduce((t, k) => t + chTpSub(parseInt(k, 10)), 0);", ".reduce((t, k) => t + chTpSub(parseInt(k, 10), (k.match(/[enh]/) || ['e'])[0]), 0);   /* c660 */")
# c660-2: 땅에 박힌 터렛은 어떤 힘에도 제자리 (몸 · 차 · 넉백에 밀려 다리 밖으로 빠지지 않게)
rep("    if (CHAPTER) for (const b of bodies) if (!b.fixed && !b.sleep && !(b.out && b.foot.x === b.px && b.foot.z === b.pz)) riverCollide(b);",
    "    if (CHAPTER) for (const b of bodies) if (!b.fixed && !b.sleep && !(b.out && b.foot.x === b.px && b.foot.z === b.pz)) riverCollide(b);\n    if (CHAPTER && chRobotAny) for (const b of bodies) if (b.turret) { if (!b.pin) b.pin = [b.foot.x, b.foot.z]; b.foot.x = b.pin[0]; b.foot.z = b.pin[1]; if (b.vel) b.vel.set(0, 0); b.knockT = 0; }   /* c660: 터렛 붙박이 */")
rep("${CH_TP_I(14)}${chTpSub(n)}</div>", "${CH_TP_I(14)}${chTpSub(n, d)}</div>")
pathlib.Path('c660_patch.py').write_text('C660_R = ' + repr(R) + '\n')
print(len(R))
