import pathlib
s = pathlib.Path('c1310.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("0.15 + 0.27 * lvE('crowbar') /* c776: 최대 150% */", "0.5 + 0.3 * lvE('crowbar') /* c1311: 50 → 200% */")
rep("crowbar: () => '+' + Math.round(15 + 27 * lvE('crowbar')) + '%'", "crowbar: () => '+' + Math.round(50 + 30 * lvE('crowbar')) + '%'")
rep("crowbar: ['건물', (n) => `+${chEuF(15 + 27 * n)}%`]", "crowbar: ['건물', (n) => `+${chEuF(50 + 30 * n)}%`]")
rep("crowbar: (n) => `건물·사물 피해 +${chEuF(15 + 27 * n)}% (나·동료)`", "crowbar: (n) => `건물·사물 피해 +${chEuF(50 + 30 * n)}% (나·동료)`")
pathlib.Path('c1311_patch.py').write_text('C1311_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
