import pathlib
s = pathlib.Path('c1527.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C에도 처음 발견 보정 (건물 안 빨강 · 주황 — 타입 A와 같은 확률 · 같은 한도)
rep("if (!CH_TYPEC) chDiscTick(dt);   /* c1515: 타입 C — 처음 발견 보정 없음 */", "chDiscTick(dt);   /* c1528: 타입 C도 켠다 (건물 안 빨강 · 주황 — 타입 A 수치) · c1515: 타입 C — 처음 발견 보정 없음 */")

pathlib.Path('c1528_patch.py').write_text('C1528_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
