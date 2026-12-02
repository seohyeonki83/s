import pathlib, re
s = pathlib.Path('c836.mjs').read_text()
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

# ══ c837: 네잎클로버 노출 시간 2배 (1.2 → 2.4초, 솟는 속도는 반 — 같은 높이) · 경찰 · 빨강 · 군인 · 사각 로봇 공격력 5% 올림 ══
rep("const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1, 1.2, 0, 1.3, 0, 1);", "const f = puff(x, 1.1, z, 0xffffff, 0.5, 2.1, 2.4 /* c837: 2배 */, 0, 0.65, 0, 1);")
rep("0.93 /* c814: 7% · c768", "0.93 * 1.05 /* c837: 5% · c814: 7% · c768", 2)
rep("0.9 * 1.05 * 1.1 * 1.1 * 0.95 /* c814: 5% · c772 · c768 · c767 · c751 */) : 0.95 * 0.95 * 1.05 * 1.1 * 0.95 /* c814: 5% · c768 · c767 · c748 */)", "0.9 * 1.05 * 1.1 * 1.1 * 0.95 * 1.05 /* c837 · c814: 5% · c772 · c768 · c767 · c751 */) : 0.95 * 0.95 * 1.05 * 1.1 * 0.95 * 1.05 /* c837 · c814: 5% · c768 · c767 · c748 */)", 2)
rep("35 * 0.95 * 1.1 / (CH_EMUL * CH_E7)", "35 * 0.95 * 1.1 * 1.05 /* c837 */ / (CH_EMUL * CH_E7)")
pathlib.Path('c837_patch.py').write_text('C837_R = ' + repr(R) + '\n')
print(len(R))
