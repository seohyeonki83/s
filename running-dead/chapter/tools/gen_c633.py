import pathlib
s = pathlib.Path('c632.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c633: 일반 동료 공격력 5% 더 (c629의 5%에 곱해서 1.05 × 1.05)
rep("* (a.mut ? 1 : 1.05)   /* c629: 일반 동료 5% */", "* (a.mut ? 1 : 1.05 * 1.05)   /* c633: 5% 더 · c629: 일반 동료 5% */")
pathlib.Path('c633_patch.py').write_text('C633_R = ' + repr(R) + '\n')
print(len(R))
