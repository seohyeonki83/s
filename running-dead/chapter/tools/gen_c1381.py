import pathlib
s = pathlib.Path('c1380.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# c1381: 한계 도전 2 없앰 — 바깥 화면 버튼을 빼고 버튼 줄 폭을 c1375로 되돌린다 (판 안 코드는 들어갈 길이 없어 잠들어 있다)
rep(r'''<button class="lim" data-lim="1">한계<br>도전</button><button class="lim l2" data-lim="2">한계<br>도전 2</button></div>`;   /* c1376 */''',
    r'''<button class="lim" data-lim="1">한계<br>도전</button></div>`;   /* c1381: 한계 도전 2 버튼 없앰 (c1376) */''')
rep(r'''#outg .gor .lim{flex:0 0 14.5%;''', r'''#outg .gor .lim{flex:0 0 19%;''')
rep(r'''#outg .gor .lim.l2{background:linear-gradient(#b684ff,#6a35c9);box-shadow:0 4px 0 #3a1a78,0 8px 18px rgba(0,0,0,.55)}#outg .gor .go:not(:disabled){white-space:nowrap}@media (max-width:379px){#outg .gor .go:not(:disabled){font-size:17px}#outg .gor .go .gc{margin-left:4px;font-size:13px}#outg .gor .lim{font-size:13px}}#outg .lmo{position:fixed''', r'''#outg .lmo{position:fixed''')
rep(r'''#outg .gor .sw{flex:0 0 26%;''', r'''#outg .gor .sw{flex:0 0 31%;''')
rep(r'''left:calc(26% - 20px)''', r'''left:calc(31% - 20px)''')
rep(r'''if (nm === 'rd-lim' || nm === 'rd-lim2') { CH_LIM = true; CH_LIM2 = nm === 'rd-lim2';''', r'''if (nm === 'rd-lim') { CH_LIM = true;''')
import pathlib; pathlib.Path('c1381_patch.py').write_text('C1381_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
