import pathlib
s = pathlib.Path('c628.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c629: 일반 동료(변이 안 한 동료) 기본 공격력 5% 올림 — 덩치 · 히드라 동료와 나는 그대로
rep("dmg *= a === me ? 1.15 * 0.9 * 0.8 * 1.1 * 1.03 : 1.15 * 1.1 * 1.07 * 1.03;",
    "dmg *= a === me ? 1.15 * 0.9 * 0.8 * 1.1 * 1.03 : 1.15 * 1.1 * 1.07 * 1.03 * (a.mut ? 1 : 1.05)   /* c629: 일반 동료 5% */;")
pathlib.Path('c629_patch.py').write_text('C629_R = ' + repr(R) + '\n')
print(len(R))
