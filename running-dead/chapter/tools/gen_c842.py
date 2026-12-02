import pathlib, re
s = pathlib.Path('c841.mjs').read_text()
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

# ══ c842: 노랑 · 주황 · 빨강 공격력 5% · 노랑 · 주황 체력 5% (빨강 체력 · 분홍은 그대로) ══
rep("35 * 0.95 * 1.1 * 1.05 /* c837 */", "35 * 0.95 * 1.1 * 1.05 * 1.05 /* c842 · c837 */")
rep(": 30 * 0.95 * 1.1 / (CH_EMUL * CH_E7)", ": 30 * 0.95 * 1.1 * 1.05 /* c842 */ / (CH_EMUL * CH_E7)")
rep("CHAPTER ? 15 * 0.95 / (CH_EMUL * CH_E7)", "CHAPTER ? 15 * 0.95 * 1.05 /* c842 */ / (CH_EMUL * CH_E7)")
rep("c.hp85 = true; }", "c.hp85 = true; c.hp105y = true; c.hp = c.maxHp = c.maxHp * 1.05; }   /* c842: 노랑 · 주황 체력 5% */")
rep("const k = (c.hp85 ? 1 / 0.85 : 1)", "const k = (c.hp85 ? 1 / 0.85 : 1) / (c.hp105y ? 1.05 : 1) /* c842: 빨강은 그대로 */")
pathlib.Path('c842_patch.py').write_text('C842_R = ' + repr(R) + '\n')
print(len(R))
