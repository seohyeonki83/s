import pathlib, re
s = pathlib.Path('c1058.mjs').read_text()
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

# c1059: 손 닿는 거리에 적이 있으면 벽은 무조건 뒤로 — 붙잡던 벽이 손 밖이어도 · 동료가 덮치려고 찜한 적이어도
rep("          if (w && !w.dead && objGap(w, z) <= chReach(z) + 0.05) {", "          if (w && !w.dead && (objGap(w, z) <= chReach(z) + 0.05 || (z === me && !hydShot && chMeAdj(z)))) {   /* c1059 */")
rep("if (c.kind !== 'citizen' || c.dead || c.marked || !chSameSp(c.space, z.space) || (!(c.hp > 0) && !chDown(c))) continue;",
    "if (c.kind !== 'citizen' || c.dead || (c.marked && !(c.hp > 0)) /* c1059: 찜당했어도 체력이 남아 나를 때리는 적은 친다 */ || !chSameSp(c.space, z.space) || (!(c.hp > 0) && !chDown(c))) continue;")

pathlib.Path('c1059_patch.py').write_text('C1059_R = ' + repr(R) + '\n')
print(len(R))
