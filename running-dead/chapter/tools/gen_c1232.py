import pathlib
s = pathlib.Path('c1231.mjs').read_text()
R = []
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new); R.append((old, new))
rep("car.tkPhT = rand(2, 3) * 4 /* c1231: 돌진 뒤 멈춤 4배 (8~12초) — 숨 고르기 */",
    "car.tkPhT = rand(4, 6) /* c1232: 돌진 뒤 멈춤 4~6초 (c1231: 8~12초) — 숨 고르기 */")
pathlib.Path('c1232_patch.py').write_text('C1232_R = ' + repr(R) + '\n')
print('ok', len(R))
