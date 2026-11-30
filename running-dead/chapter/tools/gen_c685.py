import pathlib
s = pathlib.Path('c684.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c685: 월드맵에 맵 이름 없음 (동그라미만) — 해금 연출은 동그라미 줄에서
a = "#outg .pn .go:disabled{box-shadow:0 4px 0 #20262f}"
rep(a, a + "#outg .nd .nm{display:none}")
rep("const fl = nx.querySelector('.lkI') || nx.querySelector('.nm'), [lx, ly] = ctr(fl);", "const fl = nx.querySelector('.cbx') || nx, [lx, ly] = ctr(fl);   /* c685: 이름이 없어서 동그라미 줄이 흔들리고 깨진다 */")
pathlib.Path('c685_patch.py').write_text('C685_R = ' + repr(R) + '\n'); print(len(R))
