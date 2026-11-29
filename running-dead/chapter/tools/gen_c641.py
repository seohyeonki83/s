import pathlib
s = pathlib.Path('c640.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c641: 일반 동료 공격력 4% 올림 (지금에서)
rep("* (a.mut ? 1 : 1.05 * 1.05 * 0.9)   /* c639:", "* (a.mut ? 1 : 1.05 * 1.05 * 0.9 * 1.04)   /* c641: 4% · c639:")
pathlib.Path('c641_patch.py').write_text('C641_R = ' + repr(R) + '\n')
print(len(R))
