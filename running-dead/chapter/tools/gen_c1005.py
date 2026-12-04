import pathlib, re
s = pathlib.Path('c1004.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ① 보스가 죽을 때 남은 적이 없으면 타이머 없이 바로 클리어 — 잔당 처리 시계는 남은 적이 확인될 때만 시작
rep("      if (chSf.bossOut && !alive && !chSf.won && !chRunOver) { if (chSf.mopT === undefined) chSf.mopT = CH_MOP_T; else if ((chSf.mopT -= dt) <= 0) { chSf.mopT = 0; chRunResult(false); } }   /* c1003: 잔당 처리 30초 — 못 하면 실패 */",
    "      if (chSf.bossOut && !alive && !chSf.won && !chRunOver && chSf.mopT !== undefined && (chSf.mopT -= dt) <= 0) { chSf.mopT = 0; chRunResult(false); }   /* c1003: 잔당 처리 — 못 하면 실패 · c1005: 시계는 아래 확인에서 남은 적이 있을 때만 켠다 */")
rep("chSf.won = true;   /* c650: 출동 경찰도 */", "chSf.won = true;   /* c650: 출동 경찰도 */\n        if (!chSf.won && chSf.mopT === undefined) chSf.mopT = CH_MOP_T;   /* c1005: 남은 적이 있으면 그때부터 잔당 처리 시계 (없으면 바로 클리어) */")
# ② 스테이지 강화: 스테이지 1 = 0.95 · 스테이지마다 +15% (0.95 · 1.10 · 1.25 · 1.40)
sub("  const CH_SK = CH_RUN ?", "const CH_SK = CH_RUN ? 1 + 0.25 * (CH_STG - 1) : 1;", "const CH_SK = CH_RUN ? 0.95 + 0.15 * (CH_STG - 1) : 1;   /* c1005: 스테이지 1은 5% 낮게 · 스테이지마다 +15% (0.95 · 1.10 · 1.25 · 1.40) */")
pathlib.Path('c1005_patch.py').write_text('C1005_R = ' + repr(R) + '\n')
print(len(R))
