import pathlib, re
s = pathlib.Path('c844.mjs').read_text()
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

# ══ c845: 저격 총알 선 굵기 2배 · 맞으면 멈칫 2배 (멈춤 0.05 → 0.15초 · 회복 0.2 → 0.35초) + 맞는 순간 가던 속도를 0으로 (밀리던 관성까지 끊음) — 보스 · 차 제외 ══
L = line("SNIPER_THICK = "); i = L.index("SNIPER_THICK = "); j = i + len("SNIPER_THICK = 2.2"); rep(L, L[:i] + "SNIPER_THICK = 2.2 * 2 /* c845: 2배 */" + L[j:])
rep("const CH_FLINCH_T = 0.2, CH_FLINCH_STOP = 0.05;", "const CH_FLINCH_T = 0.35, CH_FLINCH_STOP = 0.15;   /* c845: 멈칫 2배 */")
rep("if (CHAPTER && v && v.kind === 'citizen' && a && isZombie(a)) v.flT = clock;", "if (CHAPTER && v && v.kind === 'citizen' && a && isZombie(a)) { v.flT = clock; if (!v.boss && !v.bBoss && !(v.knockT > 0) && v.vel) v.vel.set(0, 0); }   /* c845: 맞는 순간 가던 속도도 끊음 */")
pathlib.Path('c845_patch.py').write_text('C845_R = ' + repr(R) + '\n')
print(len(R))
