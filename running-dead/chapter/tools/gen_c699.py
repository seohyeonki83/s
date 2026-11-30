import pathlib
s = pathlib.Path('c698.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
# c699: '자폭 스위치' → '산성 자폭 스위치' (보이는 글 전부)
rep("bomb:   { nm: '폭발 가루', wp: '자폭 스위치',", "bomb:   { nm: '폭발 가루', wp: '산성 자폭 스위치',")
rep("(테이저 · 현금 · 자폭 스위치 · 변이 주사 · 각성 주사)", "(테이저 · 현금 · 산성 자폭 스위치 · 변이 주사 · 각성 주사)")
rep("테이저건, 현금, 자폭 스위치, 산성 폭발의", "테이저건, 현금, 산성 자폭 스위치, 산성 폭발의", 2)
a = "#outg .tr2 .wi{display:flex;gap:8px;margin:12px 0 2px}"
rep(a, "#outg .eht button span{white-space:normal;line-height:1.1;text-align:center;word-break:keep-all}" + a)   # 긴 이름은 두 줄로
pathlib.Path('c699_patch.py').write_text('C699_R = ' + repr(R) + '\n'); print(len(R))
