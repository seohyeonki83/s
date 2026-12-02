import pathlib, re
s = pathlib.Path('c896.mjs').read_text()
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


# ══ c897: ① 산성 거품 더 강하게 — 크기 1.5배 · 자주 (간격 약 60%) · 김 더 자주 · 한 번에 거품 1~2개
#        ② 적 공격력 5% ↓ — 노랑 · 주황 · 일반 경찰 빼고 전부 (빨강 · 분홍 · 샷건 · 군인 · 사각 · 저격 · 터렛 · 건트럭 · 보스 · 드론 · 적 차량 충돌). 민간 차는 적이 아니라 그대로 ══
rep("  function chAcidBub(x, z, k = 1) { if (!chLitXZ(x, z)) return; const a = Math.random() * Math.PI * 2, r = rand(0, 0.35) * k;",
    "  function chAcidBub(x, z, k = 1, two = true) { if (!chLitXZ(x, z)) return; if (two && Math.random() < 0.5) chAcidBub(x, z, k, false); k *= 1.5;   /* c897: 1.5배 · 반은 두 개 */ const a = Math.random() * Math.PI * 2, r = rand(0, 0.35) * k;")
rep("    if (Math.random() < 0.45) puff(x + Math.cos(a) * r, 0.5, z + Math.sin(a) * r, 0xeef8e8,", "    if (Math.random() < 0.65 /* c897 */) puff(x + Math.cos(a) * r, 0.5, z + Math.sin(a) * r, 0xeef8e8,")
rep("(e.bt -= dt) <= 0) { e.bt = rand(0.12, 0.3);", "(e.bt -= dt) <= 0) { e.bt = rand(0.07, 0.18) /* c897 */;")
rep("e.bubT = rand(0.15, 0.32);", "e.bubT = rand(0.09, 0.19) /* c897 */;")
# ② 중앙 — landHit 맨 앞
rep("  function landHit(a, v, dmg = DAMAGE) {", "  function landHit(a, v, dmg = DAMAGE) {\n    if (CHAPTER && a && v && (v === me || isZombie(v)) && !isZombie(a) && !a.mad && !(a.kind === 'citizen' && !a.police && !a.boss && !a.vig && (a.guard || a.attacker)) && !(a.police && !a.sg && !a.military && !a.robot && !a.turret)) dmg *= 0.95;   /* c897: 노랑 · 주황 · 일반 경찰 빼고 적 공격 5% ↓ */")
# 차 충돌 (두 군데) — 민간 차는 빼고
rep("const dmg = CAR_HIT_DMG * se / CAR_SPEED * (CHAPTER && isZombie(b) ? CH_SK : 1);", "const dmg = CAR_HIT_DMG * se / CAR_SPEED * (CHAPTER && isZombie(b) ? CH_SK * (car.tr ? 1 : 0.95 /* c897 */) : 1);")
rep("    const dmg = CAR_HIT_DMG * ve / CAR_SPEED * (tkD ?", "    const dmg = (CHAPTER && isZombie(b) && !car.tr ? 0.95 /* c897: 적 차량 5% */ : 1) * CAR_HIT_DMG * ve / CAR_SPEED * (tkD ?")
pathlib.Path('c897_patch.py').write_text('C897_R = ' + repr(R) + '\n')
print(len(R))
