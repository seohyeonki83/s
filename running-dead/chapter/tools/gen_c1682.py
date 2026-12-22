# c1682: 탱크 체력 5% 더 줄임 · 탱크 포 5% 빠르게 · 타입 E 최종 보스에서 건잭 뺌
s = open('c1681.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("hp: 2 * 0.85 /* c1680: 15% 줄임 */,", "hp: 2 * 0.85 /* c1680: 15% 줄임 */ * 0.95 /* c1682: 5% 더 */, rate: 1.05 /* c1682: 포 쏘는 빠르기 */,")
rep("car.bCd = CH_TC_HW_CD; car.bZ = null;", "car.bCd = CH_TC_HW_CD / CH_BTK.rate; car.bZ = null;")
rep("h: 1, j: 1 } /* c1675 */", "h: 1 } /* c1682: 건잭 뺌 */")
open('c1682_patch.py', 'w').write('C1682_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
