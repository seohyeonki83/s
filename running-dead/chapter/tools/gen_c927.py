import pathlib, re
s = pathlib.Path('c926.mjs').read_text()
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


# ══ c927: ① 진압 로봇에 맞으면 경찰 총에 맞을 때 피 튀김의 절반쯤 (알 수 · 크기 · 퍼짐 절반) ② 산성 거품 크기 1.3배 더 ══
rep("      landHit(c, t, t === me && hasVest ? dmg * vestK(lvE('vest')) : dmg);", "      landHit(c, t, t === me && hasVest ? dmg * vestK(lvE('vest')) : dmg);\n      if (CHAPTER) { const hx = t.foot.x - (ex / e) * RADIUS * 0.5, hz = t.foot.z - (ez / e) * RADIUS * 0.5; for (let i = 0; i < 4; i++) { const a = Math.atan2(ez, ex) + rand(-1.1, 1.1), sp = rand(1.5, 3.5) * 1.5; const f = puff(hx, 0.6, hz, i % 3 ? 0xd91e1e : 0xff4a3a, rand(0.14, 0.24), rand(0.06, 0.12), rand(0.2, 0.32), Math.cos(a) * sp, rand(0.3, 1), Math.sin(a) * sp, 0.95); f.s.material.map = flashTex; f.s.renderOrder = UI - 0.5; f.peak = true; } }   /* c927: 피 튀김 — 경찰 총의 절반 */")
rep("k *= 1.5 * 1.3;   /* c912: 1.3배 더 · c897: 1.5배 · 반은 두 개 */", "k *= 1.5 * 1.3 * 1.3;   /* c927 · c912: 1.3배씩 더 · c897: 1.5배 · 반은 두 개 */")
pathlib.Path('c927_patch.py').write_text('C927_R = ' + repr(R) + '\n')
print(len(R))
