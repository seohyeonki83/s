import pathlib, re
s = pathlib.Path('c916.mjs').read_text()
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


# ══ c917: 클리어 조건이 채워진 뒤 4초 동안 판을 계속하고 (보상 주울 시간) 그 다음 클리어 창 ══
rep("    if ((CH_RUN || CH_TUT) && !chRunOver && ((CH_RUN && chSf.won) || (CH_TUT && chTutGate && chTutGate.dead && me.foot.z < chTutGateZ - 0.5))) { chRunResult(true); return; }",
    "    if (CH_RUN && chSf.won && chSf.wonAt === undefined) chSf.wonAt = clock;   /* c917 */\n    if ((CH_RUN || CH_TUT) && !chRunOver && ((CH_RUN && chSf.won && clock - chSf.wonAt >= 4 /* c917: 4초 뒤 */) || (CH_TUT && chTutGate && chTutGate.dead && me.foot.z < chTutGateZ - 0.5))) { chRunResult(true); return; }")
pathlib.Path('c917_patch.py').write_text('C917_R = ' + repr(R) + '\n')
print(len(R))
