import pathlib
s = pathlib.Path('c1523.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# ── 타입 C 출동 비율 — 3분 기준 → 4분 기준 (1분 20초 소대 최고 · 2분 40초 전투군인 최고 · 4분부터 방패대만)
rep("const chTcKind = () => { const t = Math.min(3, chC.T / 60),",
    "const chTcKind = () => { const t = Math.min(3, chC.T / 80 /* c1524: 4분 기준 */),")

pathlib.Path('c1524_patch.py').write_text('C1524_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
