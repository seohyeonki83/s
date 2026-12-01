import pathlib, re
s = pathlib.Path('c807.mjs').read_text()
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

# ══ c808: 유닛 콜라이더 25% 크게 (나 · 동료 · 히드라 · 덩치 · 분홍 변이 인간 · 시민 · 노랑 · 주황 · 빨강 · 경찰 · 샷건 · 군인 · 저격수 · 사각 로봇) — 작은 좀비만 0.3 · 보스 · 차 · 터렛 · 건트럭 포탑 · 사물은 그대로 ══
rep("  const MY_BODY = BODY;", "  const CH_UK = CHAPTER ? 1.25 : 1;   /* c808: 유닛 콜라이더 배율 */\n  const MY_BODY = BODY * CH_UK;")
rep("    b.r = BODY;                               // 부딪힘 반지름 (나만 MY_BODY)", "    b.r = BODY * (kind === 'safe' ? 1 : CH_UK);   /* c808 */   // 부딪힘 반지름 (나만 MY_BODY)")
rep("if (type === 'armor') { z.r = BODY * 1.5;", "if (type === 'armor') { z.r = BODY * 1.5 * CH_UK;")
rep("if (type === 'armor') { me.r = BODY * 1.5;", "if (type === 'armor') { me.r = BODY * 1.5 * CH_UK;")
rep("if (type === 'armor') { c.r = BODY * 1.5;", "if (type === 'armor') { c.r = BODY * 1.5 * CH_UK;")
rep("    z.r = BODY; delete z.halfH; z.mesh.scale.setScalar(1); z.force = 1; if (z.mini) chMini(z);", "    z.r = BODY * CH_UK; delete z.halfH; z.mesh.scale.setScalar(1); z.force = 1; if (z.mini) chMini(z);")
rep("    b.r = BODY; delete b.halfH; b.mesh.scale.setScalar(1);", "    b.r = BODY * CH_UK; delete b.halfH; b.mesh.scale.setScalar(1);")
rep("*/ c.r = BODY * 1.35; c.halfH = RADIUS * 1.35;", "*/ c.r = BODY * 1.35 * CH_UK /* c808 */; c.halfH = RADIUS * 1.35;")
rep("function chMini(c) { c.mini = true; c.mesh.scale.setScalar(0.5);", "function chMini(c) { c.mini = true; c.mesh.scale.setScalar(0.5); c.r = 0.3;   /* c808: 작은 좀비 콜라이더 0.3 */")
pathlib.Path('c808_patch.py').write_text('C808_R = ' + repr(R) + '\n')
print(len(R))
