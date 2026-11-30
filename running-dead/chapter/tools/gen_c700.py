import pathlib
s = pathlib.Path('c699.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
# c700: 특성 탭 빨간 점 — 포인트가 있어서가 아니라, 지금 포인트로 찍을 수 있는 특성이 있을 때만
rep('chTpLeft() > 0 ? `<span class="bd2 dot"></span>`', 'CH_TR_ON.some((k) => chTrait(k) < CH_TR_MAX && chTpLeft() >= chTrCost(chTrait(k))) ? `<span class="bd2 dot"></span>`')
pathlib.Path('c700_patch.py').write_text('C700_R = ' + repr(R) + '\n'); print(len(R))
