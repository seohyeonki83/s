import pathlib, re
s = pathlib.Path('c897.mjs').read_text()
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


# ══ c898: 샷건 경찰 — 나오는 시점 따로 (어려움 수상함부터 · 보통 수상함~경계 중간 · 쉬움 경계~비상 중간) · 한 알 절반 · 맞는 거리 1.5배 · 부채꼴 80° → 100° · 넉백 80% ══
rep("if (CHAPTER && chMixOn() /* c802 */ && !chNoMix)   /* c581: 경찰 30% → 샷건 · 군인 30% → 사각 (같은 단계부터) */ { if (type === 'police' && (chPolN += CH_MIX_K) >= 1) { chPolN -= 1; chMakeSg(c); } else if (type === 'soldier' && (chSolN += CH_MIX_K) >= 1) { chSolN -= 1; chMakeRobot(c); } }",
    "if (CHAPTER && !chNoMix)   /* c581 · c898: 경찰 30% → 샷건 (샷건 시점) · 군인 30% → 사각 (섞임 시점) */ { if (type === 'police' && chSgOn() && (chPolN += CH_MIX_K) >= 1) { chPolN -= 1; chMakeSg(c); } else if (type === 'soldier' && chMixOn() && (chSolN += CH_MIX_K) >= 1) { chSolN -= 1; chMakeRobot(c); } }")
rep("const chMixOn = () => CHAPTER && deaths >= chMixAt();", "const chMixOn = () => CHAPTER && deaths >= chMixAt();\n  const chSgAt = () => !CH_RUN ? chMixAt() : CH_DIF === 'h' ? CH_AL_AT[0] : CH_DIF === 'n' ? (CH_AL_AT[0] + CH_AL_AT[1]) / 2 : (CH_AL_AT[1] + CH_AL_AT[2]) / 2;   /* c898: 샷건 경찰 — 어려움 수상함 · 보통 수상함~경계 중간 · 쉬움 경계~비상 중간 */\n  const chSgOn = () => CHAPTER && deaths >= chSgAt();")
rep("const SG_ARC = Math.PI * 80 / 180;", "const SG_ARC = Math.PI * 100 / 180;   /* c898: 80° → 100° (양쪽 10°씩) */")
rep("const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1   /* c801: 1.1배 */", "const R = c.sight * 0.8 * 0.7 * 0.85 * 1.1 * 1.5 /* c898: 맞는 거리 1.5배 */   /* c801: 1.1배 */")
rep("* 18 / 24.9375 /* c895: 한 알 18 */ / (CH_EMUL * CH_E7);", "* 18 / 24.9375 /* c895: 한 알 18 */ * 0.5 /* c898: 절반 */ / (CH_EMUL * CH_E7);")
rep("const D = SNIPER_KD * (1 - 0.5 * Math.min(1, e / R));", "const D = SNIPER_KD * 0.8 /* c898: 넉백 80% */ * (1 - 0.5 * Math.min(1, e / (R / 1.5)));   /* c898: 거리별 넉백은 예전 범위 기준 그대로 */")
pathlib.Path('c898_patch.py').write_text('C898_R = ' + repr(R) + '\n')
print(len(R))
