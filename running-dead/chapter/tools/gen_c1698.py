# c1698: 장갑차 체력 10% 더 낮추기 · 대도시 두 번째 중간 보스 = 장갑차 1 (어려움 + 건트럭 1), 첫 번째는 불도저 그대로 · 알림 이름 = 그 차례의 첫 차 (불도저 출동 · 장갑차 출동), 보스는 탱크 군단 그대로
import io
S = io.open('c1697.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("* (car.big ? 1 : 0.9) /* c1697: 장갑차 체력 10% ↓", "* (car.big ? 1 : 0.9 * 0.9 /* c1698: 10% 더 ↓ */) /* c1697: 장갑차 체력 10% ↓")
rep("wav: { n: [{ d: 1 }, { d: 1, h: 1 }], h: [{ d: 1, g: 1 /* c1685: 2 → 1 */ }, { d: 1, h: 2 }] /* c1684 */ }", "wav: { n: [{ d: 1 }, { t: 1 }], h: [{ d: 1, g: 1 /* c1685: 2 → 1 */ }, { t: 1, g: 1 }] /* c1698: 두 번째 = 장갑차 (어려움은 건트럭도) */ }")
rep("midNm: '불도저 군단', ", "")
rep("  const chTeBossI = (d = CH_DIF)", "  const chTeWavNm = (n) => CH_TE_NM[Object.keys(chTeWav(n))[0]];   /* c1698: 중간 보스 알림 이름 = 그 차례의 첫 차 */\n  const chTeBossI = (d = CH_DIF)")
rep("(chSf.n === 0 ? CH_TEC.midNm + ' 도착까지 ' : '다음 ' + CH_TEC.midNm + ' 출동까지 ')", "chTeWavNm(chSf.n + 1) + ' 출동까지 '")
rep("tez ? CH_TEC.midNm + ' 출동'", "tez ? chTeWavNm(tez) + ' 출동'")
rep("가득하다. 불도저 군단이 길을", "가득하다. ' + chJosa(chTeWavNm(1), '과', '와') + ' ' + chJosa(chTeWavNm(2), '이', '가') + ' 길을")
io.open('c1698_patch.py', 'w', encoding='utf-8').write('C1698_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
