# c1685: 타입 E 서브 미션 = 동료 40마리 (보통 · 어려움) · 어려움 100초 건트럭 2 → 1
s = open('c1684.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("h: [{ d: 1, g: 2 }, { d: 1, h: 2 }] /* c1684 */ }", "h: [{ d: 1, g: 1 /* c1685: 2 → 1 */ }, { d: 1, h: 2 }] /* c1684 */ }, ally: 40 /* c1685: 서브 미션 — 동료 모으기 (난이도 공통) */")
rep("const chMisK = (n, d) => CH_TC ?", "const chMisK = (n, d) => CH_TE ? 'ally' /* c1685 */ : CH_TC ?")
rep("chMisAlly = (n, d) => !CH_TC &&", "chMisAlly = (n, d) => CH_TE ? CH_TEC.ally : !CH_TC &&")
rep("p = CH_RUN && !CH_TB && !!S[", "p = CH_RUN && !CH_TB && !CH_TE /* c1685: 스테이지 1 기록과 안 섞이게 */ && !!S[")
open('c1685_patch.py', 'w').write('C1685_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
