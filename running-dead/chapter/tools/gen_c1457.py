import pathlib
s = pathlib.Path('c1456.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("    const d = Math.min(5, Math.floor(an / 10));\n    if (d > chRbDec)", "    const d = Math.min(7 /* c1457: 60 · 70까지 (A · B 둘 다) */, Math.floor(an / 10));\n    if (d > chRbDec)")
rep("if (CH_TYPEB) { chRbHM += N[0] / 2; chRbHS += N[1] / 2; const a = Math.floor(chRbHM + 1e-9), b = Math.floor(chRbHS + 1e-9); chRbHM -= a; chRbHS -= b; chRoboOut(a); chRoboOut(b, true); } /* c1431: 타입 B — 마리수 출동 반 (0.5대는 다음으로 넘긴다) */", "if (CH_TYPEB) { const T = CH_TB_RB[k]; chRoboOut(T[0]); chRoboOut(T[1], true); } /* c1457: 타입 B — 표대로 (전 c1431: 타입 A의 반 · 0.5대는 다음으로) */")
rep("else { chRoboOut(N[0]); chRoboOut(N[1], true); } }", "else { const A = k >= 6 ? CH_TB_RB[k] : N; chRoboOut(A[0]); chRoboOut(A[1], true); } }   /* c1457: 타입 A — 20 ~ 50은 그대로 · 60 · 70은 B와 같이 */")
rep("  function chRoboDisp(dt) {", "  const CH_TB_RB = { 2: [1, 0], 3: [2, 1], 4: [2, 3], 5: [2, 3], 6: [3, 4], 7: [5, 5] };   // c1457: 타입 B — 동료 수 10단위를 처음 넘을 때 [군사 로봇, 진압 로봇] (20은 전과 같다 · 30 · 40 · 50은 A와 같다 · 60 · 70 새로)\n  function chRoboDisp(dt) {")
import pathlib; pathlib.Path('c1457_patch.py').write_text('C1457_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
