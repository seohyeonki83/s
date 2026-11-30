import pathlib
s = pathlib.Path('c665.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c666: 적 강화 = 스테이지마다 +25% 고정 (복리 아님 — 1.0 · 1.25 · 1.5 · 1.75). 전엔 2스테이지만 +25%, 그 뒤는 +10%씩이었다
rep("const CH_SK = CH_RUN ? 1 + 0.1 * (CH_STG - 1) + (CH_STG >= 2 ? 0.15 : 0) : 1;   /* c663: 2스테이지 +25% */",
    "const CH_SK = CH_RUN ? 1 + 0.25 * (CH_STG - 1) : 1;   /* c666: 스테이지마다 +25% 고정 (1.0 · 1.25 · 1.5 · 1.75) */   /* c663: 2스테이지 +25% */")
pathlib.Path('c666_patch.py').write_text('C666_R = ' + repr(R) + '\n')
print(len(R))
