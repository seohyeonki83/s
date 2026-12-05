import pathlib, re
s = pathlib.Path('c1027.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ── c1028: 분노 배율 2배 → 3배 (판 안 10단계) · 물고 있는 시간(감염)도 같은 배율로 빨리 (회복 총량은 그대로) ──
rep("const chFuryK = (n = lv('fury')) => 1.5 + 0.1 *", "const chFuryK = (n = lv('fury')) => 2 /* c1028: 2배 → 3배 */ + 0.1 *")
rep("판 안: 공격 · 이동 속도 1.5배 → 2.5배", "판 안: 공격 · 이동 · 덮치기 속도 2배 → 3배")
rep("      else if ((z.biteT -= dt) <= 0) endBite(z, true);", "      else if ((z.biteT -= dt * (z === me && chFuryT > 0 ? chFuryK() : 1) /* c1028: 분노 — 무는 시간도 */) <= 0) endBite(z, true);")
rep(": zHeal(z) / Math.max(0.05, biteK())) * dt);   // 무는 중 체력 회복", ": zHeal(z) / Math.max(0.05, biteK())) * dt * (z === me && chFuryT > 0 ? chFuryK() : 1) /* c1028: 짧아진 만큼 빨리 (총량 그대로) */);   // 무는 중 체력 회복")

pathlib.Path('c1028_patch.py').write_text('C1028_R = ' + repr(R) + '\n')
print(len(R))
