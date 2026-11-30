import pathlib
s = pathlib.Path('c662.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c663: 2스테이지 적 강화 +25% (그 뒤 +10%씩 — 1.0 · 1.25 · 1.35 · 1.45) · 서브 미션 HUD 전체 20% 작게 (비율 그대로)
rep("const CH_SK = CH_RUN ? 1 + 0.1 * (CH_STG - 1) + (CH_STG >= 2 ? 0.1 : 0) : 1;", "const CH_SK = CH_RUN ? 1 + 0.1 * (CH_STG - 1) + (CH_STG >= 2 ? 0.15 : 0) : 1;   /* c663: 2스테이지 +25% */")
rep("text-shadow:0 1px 3px rgba(0,0,0,0.9);display:flex;align-items:stretch;gap:7px}", "text-shadow:0 1px 3px rgba(0,0,0,0.9);display:flex;align-items:stretch;gap:7px;transform:scale(0.8);transform-origin:0 0}")
pathlib.Path('c663_patch.py').write_text('C663_R = ' + repr(R) + '\n')
print(len(R))
