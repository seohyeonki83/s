import pathlib, re
s = pathlib.Path('c915.mjs').read_text()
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


# ══ c916: 보스(차량 보스)가 부서지면 — 강화 가루 10개 (한 개씩 종류 랜덤 · 여러 종류 섞임) + 일반 장비 2개 ══
rep("      if (c.tank) chTankDead(c);   // c122", "      if (c.tank) chTankDead(c);   // c122\n      if (CHAPTER && CH_RUN && c.tank && !c.bossLoot) { c.bossLoot = true; const cnt = {}; for (let i = 0; i < 10; i++) { const k = CH_ENH_K[Math.floor(Math.random() * CH_ENH_K.length)]; cnt[k] = (cnt[k] || 0) + 1; } for (const k in cnt) chEnhDrop(k, cnt[k], c.x, c.z, null, 1.6, 3.4); for (let i = 0; i < 2; i++) chEqDrop(chEqPick().slice(0, -1) + '0', c.x, c.z, null); }   /* c916: 보스 → 가루 10 (종류 섞임) + 일반 장비 2 */")
pathlib.Path('c916_patch.py').write_text('C916_R = ' + repr(R) + '\n')
print(len(R))
