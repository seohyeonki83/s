import pathlib, re
s = pathlib.Path('c861.mjs').read_text()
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


# ══ c862: 노랑 공격력 = 주황의 60% (주황 한 방 30 · 0.95 · 1.1 · 1.05 의 0.6배) — 노랑만 (다른 사람 근접 공격은 그대로) ══
rep(": CHAPTER ? 15 * 0.95 * 1.05 /* c842 */ / (CH_EMUL * CH_E7) /* c727: 노랑 실제 한 방 15 */ : DAMAGE)",
    ": CHAPTER ? (b.guard ? 0.6 * 30 * 0.95 * 1.1 * 1.05 /* c862: 노랑 = 주황의 60% */ : 15 * 0.95 * 1.05 /* c842 */) / (CH_EMUL * CH_E7) /* c727: 노랑 실제 한 방 15 */ : DAMAGE)")
pathlib.Path('c862_patch.py').write_text('C862_R = ' + repr(R) + '\n')
print(len(R))
