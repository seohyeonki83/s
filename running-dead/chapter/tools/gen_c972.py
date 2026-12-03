import pathlib, re
s = pathlib.Path('c971.mjs').read_text()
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

# A: 특공대 구성
sub("      const CR = [null, [S_, G_] /* c970", "[S_, G_, G_, G_] /* c970: 3팀 군인 1 ↓ */", "[S_, G_] /* c972: 3팀 차 저1 군1 */")
sub("      let P = [['W', i ? [S_, G_, G_] : [S_, G_, G_, G_]]];", "i ? [S_, G_, G_] : [S_, G_, G_, G_]", "i === 1 ? [S_, G_] : [S_, G_, G_] /* c972: 쉬움 기준 1팀 저1군2로1 · 2팀 저2군2로1 · 3팀 저2군3로2 */")
rep("    groups[0].push('robot');   /* c971: 어려움은 군인 20% 대신 특공대마다 군사 로봇 1 더 */\n", "    /* c972: 아래에서 난이도별로 */\n")
rep("    if (CH_DIF !== 'h') return;   /* c959", "    if (CH_DIF === 'e') return; groups[0].push('soldier'); if (CH_DIF === 'h') groups[0].push('robot');   /* c972: 보통 팀마다 군인 +1 · 어려움 군인 +1 로봇 +1 */   /* c959")
# B, C: 섞임
subs("    if (CHAPTER && !chNoMix)   /* c581", [("(chPolN += CH_MIX_K)", "(chPolN += ({ e: 0.2, n: 0.3, h: 0.4 }[CH_DIF] || 0.3) /* c972: 진압 로봇 10명 중 2 · 3 · 4 */)"), (") >= 1) { chPolN -= 1; chMakeSg(c); }", ") >= 1 - 1e-9 /* c972: 소수 오차 */) { chPolN -= 1; chMakeSg(c); }"), (" else if (type === 'soldier' && chMixOn() && (chSolN += CH_MIX_K) >= 1) { chSolN -= 1; chMakeRobot(c); }", " /* c972: 군인 → 군사 로봇 섞임 없앰 */")])
sub("  const chSgAt = () =>", "CH_DIF === 'n' ? (CH_AL_AT[0] + CH_AL_AT[1]) / 2", "CH_DIF === 'n' ? CH_AL_AT[1] /* c972: 보통 경계부터 */")
# D, E: 출동
sub("    const chCarK = 1 + 0.15 * (5 - stars) / 4; chDispT =", "/ 1.15;", "/ 1.15 + (CH_DIF === 'e' ? 2 : CH_DIF === 'h' ? -3 : 0) /* c972: 쉬움 +2초 · 어려움 -3초 */;")
sub("    const [lo, hi] = CH_DISP_N[", " * (CH_DIF === 'h' ? 1.2 : 1) /* c959: 어려움 출동 경찰 20% 더 */", " /* c972: 어려움 1.2배 없앰 (c959) */")
# F, G
sub("    me.maxHp = MY_HP * CH_UPK.hp * (CHAPTER ? 1.03 /* c960", "(CHAPTER ? 1.03 /* c960", "(CHAPTER ? 1.05 /* c972: 5% ↑ */ * 1.03 /* c960")
sub("  const zDamage = (z) => CH_UPK.atk *", "(z === me ? MY_DAMAGE : ALLY_DAMAGE)", "(z === me ? MY_DAMAGE : ALLY_DAMAGE * (CHAPTER ? 1.05 /* c972: 동료 5% ↑ */ : 1))")
pathlib.Path('c972_patch.py').write_text('C972_R = ' + repr(R) + '\n')
print(len(R))
