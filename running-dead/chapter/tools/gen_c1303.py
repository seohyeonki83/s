import pathlib
s = pathlib.Path('c1302.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("owned.linger ? 1.05 + 0.09 * lvE('linger') /* c776: 최대 50% */", "owned.linger ? 1.05 + 0.13 * lvE('linger') /* c1303: 최대 70% */")
rep("linger: (n) => `감전·산성·유혹·가스·분노 시간 +${chEuF(5 + 9 * n)}%`", "linger: (n) => `감전·산성·유혹·가스·분노 시간 +${chEuF(5 + 13 * n)}%`")
rep("linger: ['지속', (n) => `+${chEuF(5 + 9 * n)}%`]", "linger: ['지속', (n) => `+${chEuF(5 + 13 * n)}%`]")
rep("(n) => `감전·산성·유혹·가스·분노 시간 +${chEuF(5 + 9 * (n))}%`", "(n) => `감전·산성·유혹·가스·분노 시간 +${chEuF(5 + 13 * (n))}%`")
pathlib.Path('c1303_patch.py').write_text('C1303_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
