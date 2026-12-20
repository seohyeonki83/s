import pathlib
s = pathlib.Path('c1573.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("const chTcStg = () => !chC ? 0 : Math.max(0, Math.min(3, Math.floor((chC.T - CH_TC_ST0) / CH_TC_STP)));",
    "const CH_TC_STT = [60, 130, 200] /* c1574: 변신 60 · 130 · 200초 */, chTcStg = () => !chC ? 0 : CH_TC_STT.filter((t) => chC.T >= t).length;")
rep("Math.ceil(CH_TC_ST0 + CH_TC_STP * (chC.stg + 1) - chC.T)", "Math.ceil(CH_TC_STT[chC.stg] - chC.T)")
pathlib.Path('c1574_patch.py').write_text('C1574_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
