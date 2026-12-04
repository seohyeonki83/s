import pathlib, re
s = pathlib.Path('c1002.mjs').read_text()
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


# 보스가 죽으면 잔당 처리 30초 — 그 안에 남은 적을 다 못 잡으면 실패
rep("      if (chSf.bossOut && !alive && !chSf.won && (chSf.chk -= dt) <= 0) {", "      if (chSf.bossOut && !alive && !chSf.won && !chRunOver) { if (chSf.mopT === undefined) chSf.mopT = CH_MOP_T; else if ((chSf.mopT -= dt) <= 0) { chSf.mopT = 0; chRunResult(false); } }   /* c1003: 잔당 처리 30초 — 못 하면 실패 */\n      if (chSf.bossOut && !alive && !chSf.won && (chSf.chk -= dt) <= 0) {")
rep("  function chSfHud() {\n    let s = '';\n", "  const CH_MOP_T = 30;   /* c1003: 보스가 죽은 뒤 잔당 처리 시간 (초) */\n  function chSfHud() {\n    let s = '';\n    if (CH_RUN && chSf.boss && chSf.mopT !== undefined && !chSf.won) s = '<span class=\"bosscd\"><i>!</i>잔당 처리 ' + Math.ceil(chSf.mopT) + '초<i>!</i></span>';   /* c1003 */\n")
rep("    return `보스 물리치기 · 남은 적 ${n}`;", "    return chBossAlive() ? `보스 물리치기 · 남은 적 ${n}` : `남은 적 ${n}`;   /* c1003: 보스가 죽은 뒤엔 남은 적만 (아래에 잔당 처리 초) */")
pathlib.Path('c1003_patch.py').write_text('C1003_R = ' + repr(R) + '\n')
print(len(R))
