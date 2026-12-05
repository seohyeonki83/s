import pathlib, re
s = pathlib.Path('c1023.mjs').read_text()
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

# ── c1024: 분노 중 덮치기 — '이번 걸음에 닿나' 판정도 분노 배율 (움직임은 이미 같은 배율이라 지나치지 않게) ──
sub("else if (d - BITE_GAP <= z.speed * POUNCE *", "* dt + 0.02) startBite(z, t);", "* (z === me && chFuryT > 0 ? chFuryK() : 1) /* c1024 */ * dt + 0.02) startBite(z, t);")

pathlib.Path('c1024_patch.py').write_text('C1024_R = ' + repr(R) + '\n')
print(len(R))
