import pathlib, re
s = pathlib.Path('c925.mjs').read_text()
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


# ══ c926: 진압 로봇 — 공격(피해)이 닿는 거리 1.2배 · 넉백 거리 · 넉백 세기 · 폭은 그대로 ══
rep("const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1 * 1.5 /* c898: 맞는 거리 1.5배 */", "const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1 * 1.5 /* c898: 맞는 거리 1.5배 */ * 1.2 /* c926: 1.2배 */")
rep("const D = e > R * 2 / 3 /* c925: 넉백 거리 3분의 1 줄임 */ ? 0 : SNIPER_KD * 0.8 /* c898: 넉백 80% */ * (1 - 0.5 * Math.min(1, e / (R / 1.5)));", "const D = e > R / 1.2 * 2 / 3 /* c925 · c926: 넉백 거리는 그대로 */ ? 0 : SNIPER_KD * 0.8 /* c898: 넉백 80% */ * (1 - 0.5 * Math.min(1, e / (R / 1.2 / 1.5)));")
pathlib.Path('c926_patch.py').write_text('C926_R = ' + repr(R) + '\n')
print(len(R))
