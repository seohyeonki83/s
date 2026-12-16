import pathlib
s = pathlib.Path('c1390.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
# ── c1391: 재생가스 무기 강화 '힐링' — 초당 2 → 5% (1단계부터) → 0단계 0% · 단계마다 +0.3% · 10단계 3% ──
rep(r"""const chGasHeal = () => chEuNew('gas_dmg', 0.02, 0.05);""", r"""const chGasHeal = () => 0.003 * chEu('gas_dmg');   /* c1391: 단계마다 +0.3% (10단계 = 초당 3%) */""")
rep(r"""초당 최대 체력의 ${chEuF(2 + 3 * (L - 1) / 9)}%""", r"""초당 최대 체력의 ${chEuF(0.3 * L)}%""")
import pathlib; pathlib.Path('c1391_patch.py').write_text('C1391_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
