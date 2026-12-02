import pathlib, re
s = pathlib.Path('c865.mjs').read_text()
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


# ══ c866: 경찰 체력 5% ↓ (샷건은 지금처럼 경찰 체력 조정을 안 물려받음) ══
rep("if (CHAPTER && c.police && !c.military) { c.hp = c.maxHp = c.maxHp * 0.95 * 0.95 /* c820 */; c.po95 = true; }",
    "if (CHAPTER && c.police && !c.military) { c.hp = c.maxHp = c.maxHp * 0.95 * 0.95 /* c820 */ * 0.95 /* c866 */; c.po95 = true; c.po866 = true; }")
rep("/ (c.po95 ? 0.95 * 0.95 : 1) /* c815: 샷건은 그대로 */", "/ (c.po95 ? 0.95 * 0.95 : 1) / (c.po866 ? 0.95 : 1) /* c866 · c815: 샷건은 그대로 */")
pathlib.Path('c866_patch.py').write_text('C866_R = ' + repr(R) + '\n')
print(len(R))
