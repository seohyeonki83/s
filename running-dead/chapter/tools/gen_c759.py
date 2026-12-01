import pathlib, re
s = pathlib.Path('c758.mjs').read_text()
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


# ══ c759: 샷건 경찰 공격력 50% 올림 · 공격 속도 25% 줄임 ══
rep("    const dmg = CH_DMG_PO / 5 * 1.4 * 2;   /* c714: 2배 */", "    const dmg = CH_DMG_PO / 5 * 1.4 * 2 * 1.5;   /* c759: 50% 더 · c714: 2배 */")
rep("c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 /* c728: 20% 빠르게 */", "c.sg ? 1 / HIT_EVERY / 0.75 / 1.2 / 0.75 /* c759: 25% 느리게 · c728: 20% 빠르게 */")
pathlib.Path('c759_patch.py').write_text('C759_R = ' + repr(R) + '\n')
print(len(R))
