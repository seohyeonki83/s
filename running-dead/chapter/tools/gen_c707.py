import pathlib, re
s = pathlib.Path('c706.mjs').read_text()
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


# ══ c707: 보물상자 10% 작게 · 강화제 박스 25% 작게 (그림과 부딪힘 반지름 같이) ══
rep("    b.mesh.scale.setScalar(0.7);              // v239: 그림만 70% (부딪힘 r 1.5는 그대로)",
    "    b.mesh.scale.setScalar(0.7 * 0.9);        // v239: 그림만 70% (부딪힘 r 1.5는 그대로)   /* c707: 10% 더 작게 */")
sub("b.fixed = true; b.r = 1.2; b.halfH = 1.425 * 0.7;", "b.r = 1.2; b.halfH = 1.425 * 0.7;", "b.r = 1.2 * 0.9; b.halfH = 1.425 * 0.7 * 0.9;   /* c707 */")
rep("CH_PROP['ebM_' + k] = { r: 0.74, w: 1.66, h: 1.46,", "CH_PROP['ebM_' + k] = { r: 0.555, w: 1.245, h: 1.095,   /* c707: 25% 작게 */")
rep("CH_PROP['ebL_' + k] = { r: 1.06, w: 2.4, h: 2.06,", "CH_PROP['ebL_' + k] = { r: 0.795, w: 1.8, h: 1.545,   /* c707: 25% 작게 */")
sub("b.mesh.material.color.setScalar(0.85 + 0.15 * k); b.mesh.scale.setScalar(0.7 * (1 + 0.08 * k));", "setScalar(0.7 * (1 + 0.08 * k))", "setScalar(0.7 * 0.9 * (1 + 0.08 * k))   /* c707 */")
pathlib.Path('c707_patch.py').write_text('C707_R = ' + repr(R) + '\n')
print(len(R))
