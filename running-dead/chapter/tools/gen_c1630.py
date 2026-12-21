import pathlib
s = pathlib.Path('c1629.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const K = C.dn >= 3 ? 0.8 * Math.pow(0.9, Math.floor((C.T - (C.t1 ??= C.T)) / 30)) /* c1580: 마지막 하나 — 30초마다 10%씩 계속 빨라진다 */ : [1, 0.9, 0.85][C.dn]",
    "const K = [1, 0.9, 0.85, 0.8][Math.min(3, C.dn)] * (chTcStg() >= 3 ? Math.pow(0.75, Math.floor((C.T - (C.t4 ??= C.T)) / 30)) : 1) /* c1630: 4단계 (마지막 변신) 뒤부터 30초마다 남은 쿨타임의 25%씩 빨라진다 (0은 안 된다) */")
pathlib.Path('c1630_patch.py').write_text('C1630_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
