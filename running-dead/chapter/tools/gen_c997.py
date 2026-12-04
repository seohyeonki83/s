import pathlib, re
s = pathlib.Path('c996.mjs').read_text()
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


# 서브 미션 창: 완료한 미션은 상태 글 없이 (보상 줄로 충분)
sub("      const st = m.done ? (m.prev ?", "m.done ? (m.prev ? '완료 · 이미 받은 보상' : '완료 · 클리어하면 보상을 받습니다') /* c996 */", "m.done ? '' /* c997: 완료면 상태 글 없음 */")
sub("/* c996: 보상 줄 · 완료는 줄 긋기", "<div style=\"font-size:14px;color:${fail ? '#ff6a6a' : '#b9c2cf'}\">${st}</div>", "${st ? `<div style=\"font-size:14px;color:${fail ? '#ff6a6a' : '#b9c2cf'}\">${st}</div>` : ''}")
pathlib.Path('c997_patch.py').write_text('C997_R = ' + repr(R) + '\n')
print(len(R))
