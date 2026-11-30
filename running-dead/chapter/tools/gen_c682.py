import pathlib
s = pathlib.Path('c681.mjs').read_text()
a = "#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}"
assert s.count(a) == 1
# c682: 시작하기 버튼 높이 고정 (열린 '시작하기'와 잠긴 안내 글의 글자 크기가 달라 버튼 높이가 바뀌던 것)
R = [(a, a + "#outg .pn .go{height:50px;padding:0;line-height:1;display:flex;align-items:center;justify-content:center;box-sizing:border-box}")]
pathlib.Path('c682_patch.py').write_text('C682_R = ' + repr(R) + '\n'); print(len(R))
