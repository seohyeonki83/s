import pathlib, re
s = pathlib.Path('c813.mjs').read_text()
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

# ══ c814: 경찰 공격력 7% · 군인 5% · 사각 로봇 5% 낮춤 (샷건 · 저격수 · 터렛 · 빨강은 그대로) ══
rep("37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 /* c768 · c767 · c758 · c754 · c748 */", "37 * 0.95 * 0.95 * 0.95 * 0.95 * 1.05 * 1.1 * 0.93 /* c814: 7% · c768 · c767 · c758 · c754 · c748 */", 2)
rep("0.9 * 1.05 * 1.1 * 1.1 /* c772 · c768 · c767 · c751 */) : 0.95 * 0.95 * 1.05 * 1.1 /* c768 · c767 · c748 */)", "0.9 * 1.05 * 1.1 * 1.1 * 0.95 /* c814: 5% · c772 · c768 · c767 · c751 */) : 0.95 * 0.95 * 1.05 * 1.1 * 0.95 /* c814: 5% · c768 · c767 · c748 */)", 2)
pathlib.Path('c814_patch.py').write_text('C814_R = ' + repr(R) + '\n')
print(len(R))
