import pathlib, re
s = pathlib.Path('c995.mjs').read_text()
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


# 인게임 서브 미션 자세히: 보상 줄 · 완료한 미션은 글자에 줄 (색은 하얀 그대로, 아이콘은 그대로)
sub("      const st = m.done ? (m.prev ? '이미 받음' : '달성!')", "const st = m.done ? (m.prev ? '이미 받음' : '달성!')", "const st = m.done ? (m.prev ? '완료 · 이미 받은 보상' : '완료 · 클리어하면 보상을 받습니다') /* c996 */")
L = line("      return `<div style=\"display:flex;align-items:center;gap:10px;text-align:left;margin:12px 0;font:800 17px/1.3 system-ui,sans-serif;color:${m.done ? '#ffd34d' : '#fff'}\">")
N = L.replace("color:${m.done ? '#ffd34d' : '#fff'}\">", "color:#fff\">", 1)
T = "<div>${chMisTxt(CH_DIF, i)}</div>"
assert N.count(T) == 1
N = N.replace(T, "<div style=\"${m.done ? 'text-decoration:line-through;text-decoration-thickness:2px' : ''}\">${chMisTxt(CH_DIF, i)}</div>")
X = "<div style=\"font-size:14px;color:${m.done ? '#ffd34d' : fail ? '#ff6a6a' : '#b9c2cf'}\">${st}</div>"
assert N.count(X) == 1
N = N.replace(X, "<div style=\"font-size:14px;color:${fail ? '#ff6a6a' : '#b9c2cf'}\">${st}</div>" + "<div style=\"display:flex;align-items:center;gap:6px;margin-top:4px;font:800 13px system-ui,sans-serif;color:#d9e1ec\"><span style=\"color:#8fa0b8\">보상</span><span style=\"display:inline-flex;align-items:center;gap:6px;${m.prev ? 'text-decoration:line-through;text-decoration-thickness:2px' : ''}\"><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_GENE_I(15)}${CH_SUB_G}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_TP_I(14)}${chTpSub(CH_STG, CH_DIF)}</span><span style=\"display:inline-flex;align-items:center;gap:2px\">${CH_GEM_I(14)}${CH_GEM_SUB}</span></span></div>")
rep(L, N + "   /* c996: 보상 줄 · 완료는 줄 긋기 (노란 글자 없앰) */")
pathlib.Path('c996_patch.py').write_text('C996_R = ' + repr(R) + '\n')
print(len(R))
