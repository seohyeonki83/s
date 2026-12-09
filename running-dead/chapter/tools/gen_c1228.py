import pathlib
s = pathlib.Path('c1227.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 군사 로봇 루프: 30~39마리 23초 1대 (그대로) · 40~49마리 12초 1대 · 50마리 이상 12초 2대
rep("const cd = an >= 40 ? 18 : 23;", "const cd = an >= 40 ? 12 /* c1228: 40마리 이상 12초 */ : 23;")
rep("chRbT = cd; chRoboOut(1);", "chRbT = cd; chRoboOut(an >= 50 ? 2 : 1) /* c1228: 50마리 이상 2대 */;")
pathlib.Path('c1228_patch.py').write_text('C1228_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
