import pathlib
s = pathlib.Path('c675.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# ══ c676: 아웃게임 아래 버튼 이름 '강화제' → '무기 강화제' (창 제목도 같이). 글자가 길어져서 셋째 버튼만 넓게 (성장 · 특성은 조금 좁게) ══
sub('<button class="ugb" data-ug="1"><span class="i">💪</span>성장</button>', "</span>강화제${chEuCan() > 0", "</span>무기 강화제${chEuCan() > 0")
sub("#outg .bt{gap:6px}#outg .bt .ugb{width:min(120px,30.5vw);position:relative;font-size:17px;gap:5px;padding:13px 0}",
    "#outg .ugb.ehb{background:linear-gradient(#3fcf8e,#16935a);box-shadow:0 4px 0 #0b5a35}",
    "#outg .ugb.ehb{background:linear-gradient(#3fcf8e,#16935a);box-shadow:0 4px 0 #0b5a35}#outg .bt .ugb{width:min(100px,25.5vw);white-space:nowrap}#outg .bt .ugb.ehb{width:min(152px,39vw)}")
sub('openSheet(`<div class="hd"><div><div class="t2">강화제</div></div><button class="x">✕</button></div><div class="ds">판 안에서 주운 강화제로', '<div class="t2">강화제</div>', '<div class="t2">무기 강화제</div>')
pathlib.Path('c676_patch.py').write_text('C676_R = ' + repr(R) + '\n')
print(len(R))
