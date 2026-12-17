import pathlib
s = pathlib.Path('c1430.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("chRoboOut(N[0]); chRoboOut(N[1], true); }", "if (CH_TYPEB) { chRbHM += N[0] / 2; chRbHS += N[1] / 2; const a = Math.floor(chRbHM + 1e-9), b = Math.floor(chRbHS + 1e-9); chRbHM -= a; chRbHS -= b; chRoboOut(a); chRoboOut(b, true); } /* c1431: 타입 B — 마리수 출동 반 (0.5대는 다음으로 넘긴다) */ else { chRoboOut(N[0]); chRoboOut(N[1], true); } }")
rep("chRoboOut(m); chRoboOut(m, true);   /* c1267", "chRoboOut(m); if (!CH_TYPEB) chRoboOut(m, true); /* c1431: 타입 B 루프엔 진압 로봇 없음 */   /* c1267")
rep("chDieN = 0 /* c1199: 이번 판에 죽은 (부활한) 횟수 */;", "chDieN = 0 /* c1199: 이번 판에 죽은 (부활한) 횟수 */, chRbHM = 0, chRbHS = 0 /* c1431: 타입 B 반 출동 나머지 */;")
rep("function chDispReset() { chDispT = -1;", "function chDispReset() { chRbHM = chRbHS = 0; chDispT = -1;")
import pathlib; pathlib.Path('c1431_patch.py').write_text('C1431_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
