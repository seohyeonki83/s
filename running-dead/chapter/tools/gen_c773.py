import pathlib, re
s = pathlib.Path('c772.mjs').read_text()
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


# ══ c773: 한 번 다 물면 최대 체력의 10% 회복 (나 · 동료 같음 · 무는 시간과 상관없이) · 틀니는 회복량 +5% × (단계+1) ══
rep("      else z.hp = Math.min(z.maxHp, z.hp + z.maxHp * zHeal(z) / Math.max(0.05, biteK()) * dt);",
    "      else z.hp = Math.min(z.maxHp, z.hp + z.maxHp * (CHAPTER ? 0.1 * (owned.teeth ? 1 + 0.05 * (1 + lvE('teeth')) : 1) / Math.max(0.05, z.biteLen || 1) /* c773: 한 번 다 물면 10% */ : zHeal(z) / Math.max(0.05, biteK())) * dt);")
pathlib.Path('c773_patch.py').write_text('C773_R = ' + repr(R) + '\n')
print(len(R))
