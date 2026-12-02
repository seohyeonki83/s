import pathlib, re
s = pathlib.Path('c901.mjs').read_text()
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


# ══ c902: ① 제압 로봇 총 — 총구 쪽으로 계단처럼 넓어지는 뭉툭한 나팔(블런더버스) 모양 ② 저격총 폭 2배 ══
rep("    sniper: [[0.0, 0.24, 0.12], [0.24, 0.52, 0.075], [0.22, 0.52, 0.17, 0.0], [0.5, 0.54, 0.2], [0.34, 0.38, 0.05, 0.11], [0.52, 1.13, 0.034], [1.1, 1.21, 0.095]],",
    "    sniper: [[0.0, 0.24, 0.24], [0.24, 0.52, 0.15], [0.22, 0.52, 0.34, 0.0], [0.5, 0.54, 0.4], [0.34, 0.38, 0.1, 0.22], [0.52, 1.13, 0.068], [1.1, 1.21, 0.19]],   /* c902: 폭 2배 */")
rep("    shotgun: [[0.0, 0.2, 0.21], [0.2, 0.42, 0.195], [0.42, 0.74, 0.15], [0.46, 0.62, 0.225], [0.72, 0.76, 0.18]],",
    "    shotgun: [[0.0, 0.2, 0.21], [0.2, 0.42, 0.195], [0.42, 0.62, 0.15], [0.46, 0.6, 0.225], [0.62, 0.7, 0.18], [0.7, 0.77, 0.23], [0.77, 0.84, 0.29]],   /* c902: 제압 로봇 — 총구 쪽으로 넓어지는 뭉툭한 나팔 */")
pathlib.Path('c902_patch.py').write_text('C902_R = ' + repr(R) + '\n')
print(len(R))
