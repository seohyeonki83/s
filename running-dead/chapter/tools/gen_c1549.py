import pathlib
s = pathlib.Path('c1548.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 박격포 로봇 이동 속도 = 내 속도의 절반 ─────────────
a = "if (CHAPTER && b.tcSpd) speed = b.tcSpd;"
rep(a, "if (CHAPTER && b.tcSpd) speed = b.tcHow && me ? me.speed * 0.5 /* c1549: 박격포 로봇 = 내 속도의 절반 */ : b.tcSpd;")
pathlib.Path('c1549_patch.py').write_text('C1549_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
