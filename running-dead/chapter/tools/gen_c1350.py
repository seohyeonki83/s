import pathlib
s = pathlib.Path('c1349.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep(": (b.attacking ? DOMAIN_FIGHT : DOMAIN)) * (b.cmd ? b.cmd.mul : 1) * armyK;", ": (b.attacking ? DOMAIN_FIGHT * (CHAPTER && b.mut === 'hydra' ? 0.6 /* c1350: 히드라 공격 지배 거리 −40% (맵 · 변이 주사 상관없이 — 내 옆에 더 붙는다) */ : 1) : DOMAIN)) * (b.cmd ? b.cmd.mul : 1) * armyK;")
import pathlib; pathlib.Path('c1350_patch.py').write_text('C1350_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
