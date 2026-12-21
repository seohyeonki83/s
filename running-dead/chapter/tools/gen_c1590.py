import pathlib
s = pathlib.Path('c1589.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("/ 360 * 1.2) /* c1544: 처음 속도의 1.2배 */", "/ 360 * 1.2) * 2 /* c1590: 보스 이동 속도 절반 */ /* c1544: 처음 속도의 1.2배 */")
pathlib.Path('c1590_patch.py').write_text('C1590_R = ' + repr(R) + '\n')
print('GEN_OK', len(R))
