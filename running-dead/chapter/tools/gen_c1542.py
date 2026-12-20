import pathlib
s = pathlib.Path('c1541.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 군수공장 쿨타임 30 · 25 · 20 · 15초 ──
rep("C.sp += [0, 25, 30, 35, 40][L.length]", "C.sp += [0, 15, 20, 25, 30][L.length] /* c1542: 30 · 25 · 20 · 15초 */")

# ── 타입 C 집 4채 중 1채 — 철창 방 + 수감자 (덩치 · 히드라 반반) ──
rep("    hill(-W, L, W, L + PAD); hill(-W, -L, W, -L - PAD);",
    "    { const H = b.map((q, i) => [q, i]).filter(([q]) => q.t === 'house'), n = Math.max(1, Math.round(H.length / 4));   /* c1542: 집 4채 중 1채 (반올림 · 적어도 1채) — 뒤쪽 벽 귀퉁이에 철창 방 */\n"
    "      for (let i = H.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [H[i], H[j]] = [H[j], H[i]]; }\n"
    "      for (const [h, pi] of H.slice(0, n)) { const sd = h.doors[0], hz = sd === 'n' || sd === 's', A = hz ? h.w : h.d, D = hz ? h.d : h.w, jw = Math.min(2.7, A - 1.4), jd = Math.min(2.2, D * 0.5), e = (A / 2 - jw / 2) * (R() < 0.5 ? -1 : 1);\n"
    "        const bk = sd === 's' || sd === 'e' ? -1 : 1, x = hz ? h.x + e : h.x + bk * (h.w / 2 - jd / 2), z = hz ? h.z + bk * (h.d / 2 - jd / 2) : h.z + e;\n"
    "        b.push({ x, z, w: hz ? jw : jd, d: hz ? jd : jw, doors: [sd], locks: [], kinds: {}, local: b.length, block: -1, t: 'jail', zone: 0, parent: pi, room: { doors: [{ s: sd, w: 1.2, ext: false }] } }); } }\n"
    "    hill(-W, L, W, L + PAD); hill(-W, -L, W, -L - PAD);")
rep("      if (B.type === 'store' || B.type === 'house' /* c1531",
    "      if (B.type === 'jail' && B.parent && B.parent.type === 'house') { chPrisoner(B); continue; }   /* c1542: 집 철창 수감자 1마리 */\n"
    "      if (B.type === 'store' || B.type === 'house' /* c1531")

# ── 한계 도전에서 나오면 — 얻은 보상이 튀어나와 탭으로 날아간다 (스테이지 클리어와 같은 연출) ──
rep("  const chAnimParse = ", "  let chLimFlyQ = null;   /* c1542: 한계 도전에서 나올 때 날릴 보상 */\n  const chAnimParse = ")
rep("    if (p[1] === 't') return { t: true, rw: rw(p[2]) };",
    "    if (p[1] === 't') return { t: true, rw: rw(p[2]) };\n    if (p[1] === 'l') return { l: true, rw: rw(p[2]) };   /* c1542: 한계 도전 */")
rep("chOutgame((st, d) => { CH_STG = st; CH_DIF = d; res('m'); }, () => res('t'), anim);",
    "chLimFlyQ = anim && anim.l && anim.rw.length ? anim : null;   /* c1542 */\n    chOutgame((st, d) => { CH_STG = st; CH_DIF = d; res('m'); }, () => res('t'), anim && anim.l ? null : anim);")
rep("    if (anim) chOgAnim(ov, anim, pre, () => {",
    "    if (chLimFlyQ) { const q = chLimFlyQ; chLimFlyQ = null; setTimeout(() => { const f = ov.querySelector('button[data-lim]'), r = f && f.getBoundingClientRect(); clrFly(f && r.width && r.bottom > 0 && r.top < window.innerHeight ? f : ov.querySelector('.map') || ov, q); }, 500); }   /* c1542: 한계 도전 보상 — 한계 도전 버튼(안 보이면 지도 가운데)에서 튀어나와 탭으로 */\n"
    "    if (anim) chOgAnim(ov, anim, pre, () => {")
rep("  function chLimEnd() {",
    "  function chLimAnimKey() {   /* c1542: 이번 판에 얻은 보상 (못 깬 웨이브 몫은 뺀 것) → 로비 연출 열쇠 */\n"
    "    if (!chLim) return ''; chLimLose(); const D = chLim.disp, e = Object.keys(D).filter((k) => k.startsWith('enh')).reduce((t, k) => t + (D[k] > 0 ? D[k] : 0), 0), F = [];\n"
    "    if (D.genes > 0) F.push('genes.' + Math.round(D.genes)); if (D.gem > 0) F.push('gem.' + Math.round(D.gem)); if (e > 0) F.push('enh.' + Math.round(e));\n"
    "    return F.length ? 'rd-anim:l:' + F.join(',') : '';\n"
    "  }\n"
    "  function chLimEnd() {")
rep("try { window.name = b.dataset.a === 'again' ? (CH_LIM2 ? 'rd-lim2' : 'rd-lim') : ''; }",
    "try { window.name = b.dataset.a === 'again' ? (CH_LIM2 ? 'rd-lim2' : 'rd-lim') : chLimAnimKey() /* c1542 */; }")
rep("chRunOver = true; try { window.name = ''; } catch (er) {} location.reload(); });",
    "const lk = CH_LIM ? chLimAnimKey() : '' /* c1542: 한계 도전을 중간에 나가도 받은 보상 연출 */; chRunOver = true; try { window.name = lk; } catch (er) {} location.reload(); });")

rep("CH_DEF[(B.parent || B).type].roof);", "(B.parent && B.parent.type === 'house' ? CH_HOUSE_ROOF[0] /* c1542: 집 철창 방 (지붕은 안 보인다) */ : CH_DEF[(B.parent || B).type].roof));")
pathlib.Path('c1542_patch.py').write_text('C1542_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
