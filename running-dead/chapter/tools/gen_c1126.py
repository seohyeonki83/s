import pathlib
s = pathlib.Path('c1125.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
# 1) 빨강·노랑·주황 공격 올린 것 되돌림
rep("      else if (a.vig || a.guard || a.attacker) dmg *= 1.1 * 1.12;   /* c1123: 빨강 · 노랑 · 주황 10% ↑ · c1125: 12% 더 */\n", "")
# 2) 체력 15% ↑ — 노랑 · 주황 (빨강은 노랑·주황에서 바뀌며 물려받는다)
A = "      if (CHAPTER) c.hp = c.maxHp = c.maxHp * 0.95 * 0.9 * 1.1 * 0.95;   /* c718: 경찰 · 군인 5% */"
rep(A, A + " if (CHAPTER && !c.police && (c.guard || c.attacker)) { c.hp = c.maxHp = c.maxHp * 1.15; }   /* c1126: 노랑 · 주황 (→ 빨강) 체력 15% ↑ */")
B = "if (to === 'guard') { c.hp = c.maxHp = chYHPof() || CH_SK * CH_E7H * GUARD_HP * 0.95 * 0.9 * 0.95 * 0.9 * 1.1 * 0.95 * 0.85 * 0.95 * 0.95;"
rep(B, B.replace("0.95 * 0.95;", "0.95 * 0.95 * 1.15 /* c1126 */;"))
# 3) 동료 덮치기 15% 빠르게
OLD = "(CHAPTER && z !== me ? 1.05 / 0.9 / 0.9 /* c816 */ : 1)"
NEW = "(CHAPTER && z !== me ? 1.05 / 0.9 / 0.9 /* c816 */ * 1.2 /* c1126: 동료 덮치기 20% 빠르게 */ : 1)"
lines = [l for l in s.split('\n') if OLD in l]
print('pounce lines', len(lines), sum(l.count(OLD) for l in lines))
for l in lines: rep('\n' + l + '\n', '\n' + l.replace(OLD, NEW) + '\n')
pathlib.Path('c1126_patch.py').write_text('C1126_R = ' + repr(R) + '\n'); print('GEN_OK')
