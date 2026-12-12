import pathlib
s = pathlib.Path('c1294.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("바로 3의 피해(강화하면 10까지)", "바로 6의 피해(강화하면 20까지)")
rep("t = `산성 ${chEuF(3 + 0.6 * chEu('bomb_dur'))}초`", "t = `쿨타임 -${chEuF(1.5 * chEu('bomb_dur'))}%` /* c1295: bomb_dur = 쿨타임 (c1111) */")
pathlib.Path('c1295_patch.py').write_text('C1295_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
