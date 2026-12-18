import pathlib
s = pathlib.Path('c1488.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 타입 B · 쉬움만: 공장 출동 15% 더 느리게 · 핵 앞 바리케이드 3 → 2
rep("const CH_TB_MK_T = 10 * 1.15", "const chTbMkT = () => CH_TB_MK_T * (CH_DIF === 'e' ? 1.15 : 1);   /* c1489: 쉬움만 15% 더 느리게 */\n  const CH_TB_MK_T = 10 * 1.15")
rep("t: CH_TB_MK_T / 2 * (i + 1),", "t: chTbMkT() / 2 * (i + 1),")
rep("M.t += CH_TB_MK_T;", "M.t += chTbMkT();")
rep("[[cz + 4.8, 0 /* c1421: 한 줄 3개만 */]]", "[[cz + 4.8, CH_DIF === 'e' ? 1 : 0 /* c1489: 쉬움 = 가운데 빼고 2개 (V자) */ /* c1421: 한 줄 3개만 */]]")
pathlib.Path('c1489_patch.py').write_text('C1489_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
