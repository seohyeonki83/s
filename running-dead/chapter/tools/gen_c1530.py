import pathlib
s = pathlib.Path('c1529.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))

# 처음 발견 보정에서 타입 C 공장 · 중간 보스 유닛을 뺀다 (c1528에서 보정을 켠 뒤 빨강 계열로 만들어지는 건잭이 하양 · 노랑으로 바뀌었다)
rep("function chTcSet(c, t) { c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.tcU = t; return c; }",
    "function chTcSet(c, t) { c.met = true; c.sleep = false; c.noMaster = true; c.master = null; c.tcU = t; c.disc = true /* c1530: 처음 발견 보정에서 뺀다 (건잭이 바뀌었다) */; return c; }")

pathlib.Path('c1530_patch.py').write_text('C1530_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
