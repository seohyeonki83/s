import pathlib, re
s = pathlib.Path('c895.mjs').read_text()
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


# ══ c896: 경보 출동 — 섞임 뒤 1.25배 없앰 · 인원 수상함 2 · 경계 2~3 · 비상 3 · 팬데믹 3~4 · 총동원령부터 4~5 ══
rep("n0 = (lo + Math.floor(Math.random() * (hi - lo + 1))) * (chMixOn() /* c802 */ ? CH_MORE : 1)", "n0 = (lo + Math.floor(Math.random() * (hi - lo + 1)))   /* c896: 섞임 뒤 1.25배 없앰 */")
rep("const CH_DISP_N = [[2, 2], [2, 3], [2, 3], [3, 4], [4, 5]] /* c894:", "const CH_DISP_N = [[2, 2], [2, 3], [3, 3], [3, 4], [4, 5]] /* c896: 비상 3 고정 · c894:")
pathlib.Path('c896_patch.py').write_text('C896_R = ' + repr(R) + '\n')
print(len(R))
