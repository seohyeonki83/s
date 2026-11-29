import pathlib
s = pathlib.Path('c638.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c639: 일반 동료 공격력 지금에서 10% 줄임 (1.05 × 1.05 × 0.9)
rep("* (a.mut ? 1 : 1.05 * 1.05)   /* c633: 5% 더 · c629: 일반 동료 5% */", "* (a.mut ? 1 : 1.05 * 1.05 * 0.9)   /* c639: 10% 줄임 · c633: 5% 더 · c629: 일반 동료 5% */")
pathlib.Path('c639_patch.py').write_text('C639_R = ' + repr(R) + '\n')
print(len(R))
