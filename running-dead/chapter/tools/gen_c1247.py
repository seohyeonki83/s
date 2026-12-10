import pathlib
s = pathlib.Path('c1246.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chRbOn = false, chRb20 = false /* c1201", "chRbOn = false, chRbDec = 0 /* c1247: 이번 판에 넘은 가장 높은 10단위 */, chRb20 = false /* c1201")
rep("    if (an >= 20 && !chRb20) { chRb20 = true; chRoboOut(2); }\n",
    "    if (an >= 20 && !chRb20) { chRb20 = true; chRoboOut(2); }\n    { const d = Math.floor(an / 10); if (d > chRbDec) { chRbDec = d; if (d >= 4) { chSgDT = 24; chRoboOut(an >= 50 ? 2 : 1, true); if (chRbOn) { chRbT = 12; chRoboOut(an >= 50 ? 2 : 1); } } } }   /* c1247: 40 · 50 … 처음 넘는 순간 바로 출동 + 루프 시계 처음부터 */\n")
rep("chRbT = 0; chSgDT = 24 /* c1240 */; chRbOn = false;", "chRbT = 0; chSgDT = 24 /* c1240 */; chRbOn = false; chRbDec = 0;")
pathlib.Path('c1247_patch.py').write_text('C1247_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
