import pathlib
s = pathlib.Path('c1489.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const chTbMkT = () => CH_TB_MK_T * (CH_DIF === 'e' ? 1.15 : 1);   /* c1489: 쉬움만 15% 더 느리게 */", "const chTbMkT = () => CH_TB_MK_T * 1.15;   /* c1490: 난이도 전부 15% 더 느리게 (c1489는 쉬움만) */")
rep("M.t = CH_TB_MK_T / 3 * (i + 1);", "M.t = chTbMkT() / 3 * (i + 1);")
pathlib.Path('c1490_patch.py').write_text('C1490_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
