import pathlib
s = pathlib.Path('c631.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c632: 건트럭 체력 20% 줄임
rep("car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 0.8; car.kw = CH_TK_K * 0.8;", "car.hpK *= 0.8 * 0.8 * 0.75 * 0.85 * 0.8 * 0.8   /* c632: 20% 더 */; car.kw = CH_TK_K * 0.8;")
pathlib.Path('c632_patch.py').write_text('C632_R = ' + repr(R) + '\n')
print(len(R))
