import pathlib, re
s = pathlib.Path('c796.mjs').read_text()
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

# ══ c797: [획득] [분해] 동그라미 — 1.5배 작게 (124 → 83) · 가운데로 모음 (사이 16) · 세로 가운데는 조이스틱 자리 그대로 ══
rep("b.style.setProperty('margin', `0 0 0 ${left ? -140 : 16}px`, 'important');", "b.style.setProperty('margin', `0 0 0 ${left ? -91 : 8}px`, 'important'); for (const [p, v] of [['width', '83px'], ['height', '83px'], ['bottom', 'calc(76.5px - var(--joyd, 0px) + env(safe-area-inset-bottom, 0px))'], ['font', '800 15px/1 var(--font)']]) b.style.setProperty(p, v, 'important');   /* c797: 1.5배 작게 · 가운데로 */")
pathlib.Path('c797_patch.py').write_text('C797_R = ' + repr(R) + '\n')
print(len(R))
