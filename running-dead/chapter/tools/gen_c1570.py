import pathlib
s = pathlib.Path('c1569.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("c.tcSpd = CH_TB_LD_SPD; c.noLure = true;\n    c.mesh.geometry = chREmpty; c.mesh.material.color.setHex(0x5b6347);", "c.tcSpd = CH_TB_LD_SPD; c.noLure = true; c.sleep = false; c.met = true; c.mopHunt = true /* c1570: 멀리 있으면 잠들어서 공장 앞에 서 있던 문제 — 건잭처럼 출동 표시 (안 잔다) */;\n    c.mesh.geometry = chREmpty; c.mesh.material.color.setHex(0x5b6347);")
pathlib.Path('c1570_patch.py').write_text('C1570_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
