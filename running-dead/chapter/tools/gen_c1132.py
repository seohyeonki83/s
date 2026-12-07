import pathlib
s = pathlib.Path('c1131.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a
    R.append((a, b))
rep("const D = boss ? 2800 : Math.round(2200 * 2 / 3);", "const D = boss ? Math.round(2800 / 1.5) /* c1132: 보스 연출 1.5배 빠르게 */ : Math.round(2200 * 2 / 3);")
rep("CHAPTER && !boss ? Math.round(3050 * 2 / 3) : 3050);", "CHAPTER && !boss ? Math.round(3050 * 2 / 3) : CHAPTER ? Math.round(3050 / 1.5) /* c1132 */ : 3050);")
pathlib.Path('c1132_patch.py').write_text('C1132_R = ' + repr(R) + '\n'); print('GEN_OK')
