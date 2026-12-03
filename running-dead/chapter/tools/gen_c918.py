import pathlib, re
s = pathlib.Path('c917.mjs').read_text()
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


# ══ c918: 불도저(2대가 나온다)는 한 대마다 절반 — 가루 5 + 일반 장비 1 (다른 보스는 가루 10 + 장비 2 그대로) ══
rep("for (let i = 0; i < 10; i++) { const k = CH_ENH_K[", "const hf = !!c.dozer; for (let i = 0; i < (hf ? 5 : 10); i++) { const k = CH_ENH_K[")
rep("for (let i = 0; i < 2; i++) chEqDrop(chEqPick().slice(0, -1) + '0', c.x, c.z, null); }   /* c916:", "for (let i = 0; i < (hf ? 1 : 2); i++) chEqDrop(chEqPick().slice(0, -1) + '0', c.x, c.z, null); }   /* c918: 불도저는 절반 · c916:")
# 나 · 동료 체력 4% 다시 (c914에서 되돌렸던 것)
rep("me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 * 1.05 : 1) /* c914: c913 되돌림 · c911 · c906 */;", "me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 * 1.05 * 1.04 : 1) /* c918: 4% 다시 · c911 · c906 */;")
rep("const allyMaxHp = () => (CHAPTER ? 1.03 * 1.05 : 1) /* c914: c913 되돌림 · c911 · c906 */ * ALLY_HP", "const allyMaxHp = () => (CHAPTER ? 1.03 * 1.05 * 1.04 : 1) /* c918: 4% 다시 · c911 · c906 */ * ALLY_HP")
pathlib.Path('c918_patch.py').write_text('C918_R = ' + repr(R) + '\n')
print(len(R))
