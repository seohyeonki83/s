import pathlib, re
s = pathlib.Path('c824.mjs').read_text()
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

# ══ c825: 카메라 흔들림 3배 (작게 0.27 · 보통 0.66 · 강하게 1.5) · 시간도 늘림 (줄어드는 속도 작게 7 · 보통 5 · 강하게 3.2 — 전엔 모두 9) ══
rep("let chShA = 0, chShT = 0;", "let chShA = 0, chShT = 0, chShD = 9;")
rep("const a = k === 's' ? 0.09 : k === 'b' ? 0.5 : 0.22; if (a > chShA) chShA = a; }", "const a = (k === 's' ? 0.09 : k === 'b' ? 0.5 : 0.22) * 3 /* c825 */; if (a > chShA) { chShA = a; chShD = k === 's' ? 7 : k === 'b' ? 3.2 : 5; } }")
rep("chShA *= Math.exp(-d * 9);", "chShA *= Math.exp(-d * chShD);   /* c825 */")
pathlib.Path('c825_patch.py').write_text('C825_R = ' + repr(R) + '\n')
print(len(R))
