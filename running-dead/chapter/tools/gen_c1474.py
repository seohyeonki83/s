import pathlib
s = pathlib.Path('c1473.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("#outg .sbt .sbb .i{display:flex;font-size:17px}", "#outg .sbt .sbb .i{display:flex;font-size:17px}\n#outg .sbt .sbb .bd2.dot{position:absolute;top:-5px;right:-3px;width:14px;height:14px;padding:0;border-radius:50%;background:#ff3b5c;border:2px solid #0d1117;box-shadow:0 2px 4px rgba(0,0,0,.5);box-sizing:content-box}")
pathlib.Path('c1474_patch.py').write_text('C1474_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
