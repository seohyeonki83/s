import pathlib
s = pathlib.Path('c1282.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (len > dw / 2 + 1e-6) { ok = false; break; } }", "if (len >= dw - 1e-6) { ok = false; break; } }   /* c1283: 문 폭보다 작으면 (전: 절반 이하) */")
rep("// c1282: 문이 부서질 때 양옆 자투리 벽 (문 폭의 절반 이하) 도 같이 부서진다", "// c1282 · c1283: 문이 부서질 때 양옆 자투리 벽 (문 폭보다 작은 것) 도 같이 부서진다")
pathlib.Path('c1283_patch.py').write_text('C1283_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
