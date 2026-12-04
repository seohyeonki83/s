import pathlib, re
s = pathlib.Path('c991.mjs').read_text()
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


# 특성 목록은 다시 한 줄에 하나씩 (원래처럼) · 강화 버튼은 성장 바로 위에 붙박이
sub("      const row = (d) => { const l = chTrait(d.k)", "sl + '/10' /* c990: 두 칸 배치라 '단계' 뺌 */", "sl + '/10단계' /* c992: 다시 한 줄씩이라 '단계' 되살림 */")
L = line('#outg .gs .tr2 .up{height:44px')
rep(L, L + '\n/* c992: 특성 한 줄씩 · 강화 버튼은 성장 바로 위 (tr2를 풀어서 버튼이 판의 아래쪽으로) */\n'
  "#outg .gs .tr2{display:contents}#outg .gs .tr2 .ds2{flex:none}"
  "#outg .gs .tr2 .tl{display:flex;flex-direction:column;gap:5px}"
  "#outg .gs .tr2 .tt{padding:4px 10px;gap:10px}#outg .gs .tr2 .tt .ic{width:28px;height:28px;font-size:17px}"
  "#outg .gs .tr2 .tg30{margin-top:3px!important}#outg .gs .tr2 .tg30 i{height:8px!important}"
  "#outg .gs .tr2 .up{margin-top:auto;height:42px}#outg .gs .tr2 .ds2{padding-top:8px;padding-bottom:8px;margin-bottom:6px}"
  "#outg .gs .gsu{margin-top:0;padding-top:7px}#outg .gs .tl{margin-bottom:8px}#outg .gs .ug{padding-top:6px;padding-bottom:6px;margin-bottom:5px}")
pathlib.Path('c992_patch.py').write_text('C992_R = ' + repr(R) + '\n')
print(len(R))
