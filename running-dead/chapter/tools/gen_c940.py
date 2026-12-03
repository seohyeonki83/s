import pathlib, re
s = pathlib.Path('c939.mjs').read_text()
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

# 공격하는 코드에서만 '노림' 기록 → 레이저는 그것만 따른다
rep("    c.inRange = true;\n", "    c.inRange = true; if (c.sniper) { c.lzZ = z; c.lzT = clock; }   /* c940: 저격 레이저 = 공격 중일 때만 */\n")
rep("    if (!c.military) return;\n", "    if (!c.military) return;\n    if (CHAPTER && c.sniper) { const q = nearestZombie(c, c.boostT > 0 ? c.boostSight : c.fb ? c.sight0 : c.sight, true); if (q) { c.lzZ = q; c.lzT = clock; } }   /* c940: 움직이며 쏘는 중에도 노림 기록 */\n")
rep("      const z = nearestZombie(b, b.boostT > 0 ? b.boostSight : b.fb ? b.sight0 : b.sight, true); if (!z) continue;",
    "      const z = b.lzZ; if (!z || !(clock - b.lzT < 0.4) || !isZombie(z) || z.hp <= 0) continue;   /* c940: 0.4초 안에 공격 코드가 노린 대상만 (쏜 뒤 0.3초 멈춤 포함) */")
pathlib.Path('c940_patch.py').write_text('C940_R = ' + repr(R) + '\n')
print(len(R))
