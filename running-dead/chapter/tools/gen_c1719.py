# c1719: 다음 스테이지는 어려움까지 깨야 열린다 (전: 보통만 깨도 열림 · 이미 들어간 스테이지는 그대로)
import io
S = io.open('c1718.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  const chBrAv = (c, l) =>", "  const CH_BR_NXT = 'h';   // c1719: 다음 스테이지를 여는 난이도\n  const chBrAv = (c, l) =>")
rep("p !== undefined && chBrC((c - 1) + '_' + p, 'e') &&", "p !== undefined && chBrC((c - 1) + '_' + p, CH_BR_NXT) &&")
rep("chBrC((c - 1) + '_' + B.pk[c - 1], 'e') ? '이어진 길이 아니에요' : '앞 스테이지를 클리어하면 열려요'", "chBrC((c - 1) + '_' + B.pk[c - 1], CH_BR_NXT) ? '이어진 길이 아니에요' : `앞 스테이지 ${CH_DIF_NM[CH_BR_NXT]}을 클리어하면 열려요`")
rep("B.pk[c + 1] === undefined && chBrC(c + '_' + a, 'e') ? 'next'", "B.pk[c + 1] === undefined && chBrC(c + '_' + a, CH_BR_NXT) ? 'next'")
io.open('c1719_patch.py', 'w', encoding='utf-8').write('C1719_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
