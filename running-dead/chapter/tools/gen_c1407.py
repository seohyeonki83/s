import pathlib
s = pathlib.Path('c1406.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_TB_SK = ['taser', 'meat', 'heal', 'wave'];", "CH_TB_SK = ['taser', 'meat', 'wave'];   /* c1407: 회복가스 뺌 */")
import pathlib; pathlib.Path('c1407_patch.py').write_text('C1407_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
