import pathlib, re
s = pathlib.Path('c789.mjs').read_text()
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


# ══ c790: 바닥에 떠 있는 장비(판 안 장비 14종 · 장비 5종) — 크기 2배 · 맨 위에 그린다 (무기 · UI 그대로) ══
rep("p.s.renderOrder = UI - 1; p.s.scale.set(1.65, 1.65, 1);", "const eqK = CHAPTER && ITEM[kind] && ITEM[kind].passive ? 2 : 1; p.s.renderOrder = eqK > 1 ? UI_ME + 10 : UI - 1; p.s.scale.set(1.65 * eqK, 1.65 * eqK, 1);   /* c790: 장비는 2배 · 맨 위 */")
rep("p.s.renderOrder = UI - 1; p.s.scale.set(1.25, 1.25, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);", "p.s.renderOrder = UI_ME + 10; p.s.scale.set(2.5, 2.5, 1); p.s.position.set(x, 0.7, z); scene.add(p.s);   /* c790: 2배 · 맨 위 */")
pathlib.Path('c790_patch.py').write_text('C790_R = ' + repr(R) + '\n')
print(len(R))
