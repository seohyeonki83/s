import pathlib
s = pathlib.Path('c680.mjs').read_text()
R = []
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
# c681: 월드맵 산 (바위 삼각형 · 눈 덮인 꼭대기) 없앰
for a in ['<g fill="#7a7466" stroke="#4d483d" stroke-width="5">', '<g fill="#ece7da" opacity="0.85">']:
    R.append((line(a) + '\n', ''))
pathlib.Path('c681_patch.py').write_text('C681_R = ' + repr(R) + '\n'); print(len(R))
