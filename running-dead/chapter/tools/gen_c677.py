import pathlib
s = pathlib.Path('c676.mjs').read_text()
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

# ══ c677: 아웃게임 아래 버튼 이름 '무기 강화제' → '무기 강화' (창 제목도 같이). 버튼 폭을 글자 길이에 맞춘다 ══
sub('<button class="ugb" data-ug="1"><span class="i">💪</span>성장</button>', "</span>무기 강화제${chEuCan() > 0", "</span>무기 강화${chEuCan() > 0")
sub("#outg .bt{gap:6px}#outg .bt .ugb{width:min(120px,30.5vw);position:relative;font-size:17px;gap:5px;padding:13px 0}",
    "#outg .bt .ugb{width:min(100px,25.5vw);white-space:nowrap}#outg .bt .ugb.ehb{width:min(152px,39vw)}",
    "#outg .bt .ugb{width:min(106px,27vw);white-space:nowrap}#outg .bt .ugb.ehb{width:min(138px,35.5vw)}")
sub('openSheet(`<div class="hd"><div><div class="t2">무기 강화제</div></div><button class="x">✕</button></div>', '<div class="t2">무기 강화제</div>', '<div class="t2">무기 강화</div>')
pathlib.Path('c677_patch.py').write_text('C677_R = ' + repr(R) + '\n')
print(len(R))
