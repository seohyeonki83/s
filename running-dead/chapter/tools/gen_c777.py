import pathlib, re
s = pathlib.Path('c776.mjs').read_text()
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


# ══ c777: 랜드마크 보물상자 — 무기 60% · 장비 40% (그 안에서는 완전 랜덤) · 집 · 창고는 그대로 ══
rep("  function chLoot(type) {                     // 그 건물 금고에서 나올 것",
    "  const CH_LM_SAFE = new Set(['bank', 'police', 'fire', 'mart', 'hospital', 'army', 'library', 'conv', 'gym']), CH_WPN5 = ['bomb', 'mutate', 'taser', 'awaken', 'cash'];   /* c777 */\n"
    "  const chLmPick = (pool) => { const W = pool.filter((k) => CH_WPN5.includes(k)), E = pool.filter((k) => !CH_WPN5.includes(k)), G = !E.length ? W : !W.length ? E : Math.random() < 0.6 ? W : E; return G.length ? G[Math.floor(Math.random() * G.length)] : null; };   /* c777: 랜드마크 = 무기 60% · 장비 40% */\n"
    "  function chLoot(type) {                     // 그 건물 금고에서 나올 것")
rep("    const T = CH_DROP[type]; let r = Math.random() * (T.spec.length * T.p + T.rest);",
    "    if (CH_LM_SAFE.has(type)) return chLmPick(CH_ITEMS);   /* c777 */\n    const T = CH_DROP[type]; let r = Math.random() * (T.spec.length * T.p + T.rest);")
rep("    const T = CH_DROP[b.B && b.B.type] || CH_DROP.house, pool = un.length ? un : upg,",
    "    if (b.B && CH_LM_SAFE.has(b.B.type)) return chLmPick(un.length ? un : upg);   /* c777: 다 찬 것 바꿀 때도 60 · 40 */\n    const T = CH_DROP[b.B && b.B.type] || CH_DROP.house, pool = un.length ? un : upg,")
pathlib.Path('c777_patch.py').write_text('C777_R = ' + repr(R) + '\n')
print(len(R))
