import pathlib, re
s = pathlib.Path('c1010.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── 부활 무적 중엔 내 캐릭터가 깜빡인다 (체력바는 그대로) ──
rep("      b.mesh.visible = !hide;\n      b.mesh.position.copy(b.foot)",
    "      b.mesh.visible = !hide && !(CHAPTER && b === me && chInvT > 0 && Math.floor(chInvT * 8) % 2);   // c1011: 부활 무적 깜빡임 (1초에 4번)\n      b.mesh.position.copy(b.foot)")

pathlib.Path('c1011_patch.py').write_text('C1011_R = ' + repr(R) + '\n')
print(len(R))
