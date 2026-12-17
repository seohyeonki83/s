import pathlib
s = pathlib.Path('c1420.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const CH_TB_COREK = 12;", "const CH_TB_COREK = 24; /* c1421: 2배 */")
rep("const CH_TB_MK_T = 14 /* c1404: 공장마다 14초 (둘이 엇갈려 7초에 하나) */", "const CH_TB_MK_T = 10 /* c1421: 다시 공장마다 10초 (둘이 엇갈려 5초에 하나) */")
rep("for (const [BZ, fr] of [[cz + 4.8, 1 /* c1417: 뒷줄도 가운데 빼고 둘을 V자로 (2 + 2) */], [cz + 4.8 + 3.4, 1]])", "for (const [BZ, fr] of [[cz + 4.8, 0 /* c1421: 한 줄 3개만 */]])")
import pathlib; pathlib.Path('c1421_patch.py').write_text('C1421_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
