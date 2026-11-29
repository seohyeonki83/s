import pathlib
s = pathlib.Path('c625.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c626: 건물 벽이 부서질 때 튀는 잔해 조각 크기를 반으로 (0.45 → 0.225 · 개수 · 속도 · 먼지는 그대로)
rep("debris(hx, hzz, 30, [0x2b2b2b, 0x3a3a3a, 0x555555], 0.45, 7);", "debris(hx, hzz, 30, [0x2b2b2b, 0x3a3a3a, 0x555555], 0.225   /* c626: 잔해 크기 반 */, 7);")
pathlib.Path('c626_patch.py').write_text('C626_R = ' + repr(R) + '\n')
print(len(R))
