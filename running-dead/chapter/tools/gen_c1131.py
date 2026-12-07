import pathlib
s = pathlib.Path('c1130.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("c.force = c.state === 'lured' ? LURED_FORCE : c.sniper ? 5 : 1;", "c.force = c.state === 'lured' ? LURED_FORCE : c.sniper ? 5 : CHAPTER && c.sg ? 5 * 2 / 3 /* c1131: 진압 로봇 무게 = 저격수의 2/3 */ : 1;")
rep("/ 0.75 * 1.15 /* c1129: 진압 공속 15% 느리게 */", "/ 0.75 * 1.07 /* c1131: 진압 공속 7% 느리게 (c1129 15% 대신) */")
rep("/ 0.75 * 1.15 /* c1129 */ : 1)", "/ 0.75 * 1.07 /* c1131 */ : 1)")
pathlib.Path('c1131_patch.py').write_text('C1131_R = ' + repr(R) + '\n'); print('GEN_OK')
