import pathlib
s = pathlib.Path('c1091.mjs').read_text()
A = "#outg .bt .ugb.ehb{width:min(130px,33vw)!important}"
assert s.count(A) == 1
# c1092: 좁은 화면 (갤럭시 360px) — 아래 버튼 글자 · 강화제 수가 칸 밖으로 나가지 않게
R = [(A, A + "@media (max-width:379px){#outg .bt{gap:4px;padding-left:5px;padding-right:5px}#outg .bt .ugb{font-size:15px!important;gap:3px!important}#outg .bt .ugb .i{font-size:19px}#outg .bt .ugb.ehb{font-size:14px!important;gap:2px!important;flex:1.25}#outg .bt .ugb.ehb .i img,#outg .bt .ugb.ehb .i svg{width:16px!important;height:16px!important}#outg .eh2 .ehw{gap:3px}#outg .eh2 .ehw span{font-size:12px;gap:2px}#outg .eh2 .ehw span img{width:15px;height:15px}}")]
pathlib.Path('c1092_patch.py').write_text('C1092_R = ' + repr(R) + '\n'); print('GEN_OK')
