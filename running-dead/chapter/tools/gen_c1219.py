import pathlib
s = pathlib.Path('c1218.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 소탕 = 첫 클리어 유전자 · 강화제 19 그대로 — 서브 미션 완료 100% · 안 했으면 80% (c1199 20% 깎은 것 되돌림)
rep("const CH_SW_K = 0.8;", "const CH_SW_K = 1 /* c1219: 깎지 않음 — 서브 미션 완료 100% · 전 80% */;")
pathlib.Path('c1219_patch.py').write_text('C1219_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
