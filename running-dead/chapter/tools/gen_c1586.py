import pathlib
s = pathlib.Path('c1585.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("M.tcW = C.fac.indexOf(M) * 7.5 /* c1584: 7.5초 터울 */;", "M.tcW = C.fac.indexOf(M) * CH_TC_FCD / 4 /* c1586: 터울 = 쿨타임 ÷ 4 (지금 10초) */;")
rep("M.tcW += 40 /* c1585: 쿨타임 40초 */ * K;", "M.tcW += CH_TC_FCD * K;")
rep("  function chTcDispatch(M) {", "  const CH_TC_FCD = 40;   /* c1585: 공장 출동 쿨타임 40초 */\n  function chTcDispatch(M) {")
pathlib.Path('c1586_patch.py').write_text('C1586_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
