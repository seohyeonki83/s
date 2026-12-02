import pathlib, re
s = pathlib.Path('c840.mjs').read_text()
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

# ══ c841: 촉매제 아이콘 — 보라 · 주황 두 색이 섞인 약물 ══
rep('''<path d="M8.2 15h7.6l2 3.5a1 1 0 0 1-.9 1.5H7.1a1 1 0 0 1-.9-1.5z" fill="#4fd08a"/><circle cx="11" cy="17.5" r="0.9" fill="#d9ffe9"/><circle cx="14" cy="16.3" r="0.6" fill="#d9ffe9"/>');   // c19: 촉매제''',
    '''<path d="M8.2 15h7.6l2 3.5a1 1 0 0 1-.9 1.5H7.1a1 1 0 0 1-.9-1.5z" fill="#a35cff"/><path d="M11.6 15h4.2l2 3.5a1 1 0 0 1-.9 1.5h-4.1c1.3-1-1.1-2.1.4-3.2.9-.7-.3-1.2-1.6-1.8z" fill="#ff8a2a"/><circle cx="9.6" cy="17.6" r="0.9" fill="#e2c9ff"/><circle cx="14.6" cy="16.4" r="0.7" fill="#ffd2a6"/><circle cx="12.4" cy="12.6" r="0.6" fill="#ff8a2a"/><circle cx="11.2" cy="10.8" r="0.45" fill="#a35cff"/>');   /* c841: 보라 · 주황 */   // c19: 촉매제''')
pathlib.Path('c841_patch.py').write_text('C841_R = ' + repr(R) + '\n')
print(len(R))
