# c1683: 타입 E 어려움 — 출동표: 불도저 2 / 불도저 2 · 박격포 2 / 탱크 1 · 박격포 2 (나머지 규칙은 다른 맵 어려움과 같은 표)
s = open('c1682.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("wav: [{ d: 1, g: 2 } /* c1663 */, { d: 2, h: 1 }], boss: { b: 1 /* c1672: 탱크 */, h: 1 } /* c1682: 건잭 뺌 */,", "wav: { n: [{ d: 1, g: 2 } /* c1663 */, { d: 2, h: 1 }], h: [{ d: 2 }, { d: 2, h: 2 }] } /* c1683: 규칙 표(n 보통 · h 어려움)마다 */, boss: { n: { b: 1 /* c1672: 탱크 */, h: 1 } /* c1682: 건잭 뺌 */, h: { b: 1, h: 2 } },")
rep("const CH_TE_DIF = { e: 'n' };", "const CH_TE_DIF = { e: 'n', h: 'h' /* c1683: 어려움 */ };")
rep("CH_TEC.wav[Math.min(CH_TEC.wav.length, n) - 1]", "CH_TEC.wav[CH_DIF][Math.min(CH_TEC.wav[CH_DIF].length, n) - 1]")
rep("const CH_TE_BOSS = [CH_TEC.bossNm, chTeTxt(CH_TEC.boss), 'btank'];", "const chTeBossI = () => [CH_TEC.bossNm, chTeTxt(CH_TEC.boss[CH_DIF]), 'btank'];")
rep("CH_TE ? CH_TE_BOSS /* c1642 */", "CH_TE ? chTeBossI() /* c1642 */")
rep("chTeQ(CH_TEC.boss, { boss: true })", "chTeQ(CH_TEC.boss[CH_DIF], { boss: true })")
rep("const chBossN = () => !CH_RUN ?", "const chBossN = () => CH_TYPEE ? CH_TEC.at.length /* c1683: 타입 E는 난이도와 상관없이 중간 보스 2 + 보스 */ : !CH_RUN ?")
assert 'CH_TE_BOSS' not in s
open('c1683_patch.py', 'w').write('C1683_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
