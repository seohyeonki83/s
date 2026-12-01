import pathlib, re
s = pathlib.Path('c802.mjs').read_text()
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

# ══ c803: 샷건 경찰 — 한 방 5% 올림 (25 → 26.25) · 맞는 거리는 c801 그대로 (원본의 1.1배) · 부채꼴 80° 그대로 ══
rep("const dmg = 25 / (CH_EMUL * CH_E7);   /* c801: 한 방 25 */", "const dmg = 25 * 1.05 / (CH_EMUL * CH_E7);   /* c803: 5% · c801: 한 방 25 */")
pathlib.Path('c803_patch.py').write_text('C803_R = ' + repr(R) + '\n')
print(len(R))
