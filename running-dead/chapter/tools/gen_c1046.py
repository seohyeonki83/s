import pathlib, re
s = pathlib.Path('c1045.mjs').read_text()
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

# c1046: 보스 그림 되살림 · 소탕 보상 돋보기는 소탕 버튼 오른쪽 위 작은 동그라미로
rep("<button class=\"swi\" data-swi=\"1\"><span class=\"mg\">${CH_MIS_MAG0}</span><small>소탕 보상</small></button></div>`;",
    "${bo ? `<img src=\"${BI[2] === 'bbot' ? CH_BBOT_IMG : CH_BOSS_IMG[BI[2]] || CH_BOSS_IMG.tank}\" alt=\"\">` : ''}</div>`;   /* c1046: 보스 그림 다시 */")
rep("h += `<div class=\"gor\"><button class=\"sw\"", "h += `<div class=\"gor\"><button class=\"swi\" data-swi=\"1\" aria-label=\"소탕 보상\">${CH_MIS_MAG0}</button><button class=\"sw\"")
rep("#outg .gof:empty{display:none}", "#outg .gof:empty{display:none}\n#outg .gor{position:relative}#outg .gor .swi{position:absolute;z-index:3;left:calc(31% - 20px);top:-11px;width:28px;height:28px;padding:0;border-radius:50%;border:2px solid #1b3f80;background:#eaf3ff;color:#1b3f80;display:flex;align-items:center;justify-content:center;font-size:15px;box-shadow:0 2px 6px rgba(0,0,0,.5)}#outg .gor .swi svg path,#outg .gor .swi svg circle{stroke:#1b3f80}")

pathlib.Path('c1046_patch.py').write_text('C1046_R = ' + repr(R) + '\n')
print(len(R))
