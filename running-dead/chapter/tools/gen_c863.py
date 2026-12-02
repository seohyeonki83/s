import pathlib, re
s = pathlib.Path('c862.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c863: 노랑 · 주황 · 빨강 체력 5% ↑ · 공격력 5% ↑ / 경찰 · 군인 · 사각 · 샷건 공격력 5% ↓ ══
# 체력 — 노랑 · 주황 (빨강은 주황에서 바뀔 때 k를 거쳐 다시 맞춰지므로 거기에도 5%)
rep("c.hp85 = true; c.hp105y = true; c.hp = c.maxHp = c.maxHp * 1.05; }", "c.hp85 = true; c.hp105y = true; c.hp = c.maxHp = c.maxHp * 1.05 * 1.05 /* c863 */; }")
# 빨강은 주황에서 바뀌며 주황의 5%를 그대로 물려받는다 (따로 곱하지 않음)
# 공격력 — 빨강 · 주황 · 노랑 (노랑은 주황의 60% 그대로)
rep("b.vig ? 35 * 0.95 * 1.1 * 1.05 * 1.05 /* c842 · c837 */", "b.vig ? 35 * 0.95 * 1.1 * 1.05 * 1.05 * 1.05 /* c863 · c842 · c837 */")
rep(": 30 * 0.95 * 1.1 * 1.05 /* c842 */ / (CH_EMUL * CH_E7)", ": 30 * 0.95 * 1.1 * 1.05 * 1.05 /* c863 · c842 */ / (CH_EMUL * CH_E7)")
rep("(b.guard ? 0.6 * 30 * 0.95 * 1.1 * 1.05 /* c862: 노랑 = 주황의 60% */", "(b.guard ? 0.6 * 30 * 0.95 * 1.1 * 1.05 * 1.05 /* c863 · c862: 노랑 = 주황의 60% */")
# 경찰 · 군인 · 사각 (두 군데씩) · 샷건
rep("0.9 * 1.05 * 1.1 * 1.1 * 0.95 * 1.05 /* c837 · c814: 5% · c772", "0.9 * 1.05 * 1.1 * 1.1 * 0.95 * 1.05 * 0.95 /* c863 · c837 · c814: 5% · c772", 2)
rep("0.95 * 0.95 * 1.05 * 1.1 * 0.95 * 1.05 /* c837 · c814: 5% · c768 · c767 · c748 */", "0.95 * 0.95 * 1.05 * 1.1 * 0.95 * 1.05 * 0.95 /* c863 · c837 · c814: 5% · c768 · c767 · c748 */", 2)
rep("37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 * 0.93 * 1.05 /* c837: 5%", "37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 * 0.93 * 1.05 * 0.95 /* c863 · c837: 5%", 2)
rep("const dmg = 25 * 1.05 / (CH_EMUL * CH_E7);", "const dmg = 25 * 1.05 * 0.95 /* c863 */ / (CH_EMUL * CH_E7);")
pathlib.Path('c863_patch.py').write_text('C863_R = ' + repr(R) + '\n')
print(len(R))
