import pathlib
s = pathlib.Path('c1250.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("const SG_ARC = Math.PI * 90 / 180 /* c1249: 100° → 90° (양옆 5°씩) */", "const SG_ARC = Math.PI * 76 / 180 /* c1251: 90° → 76° (양옆 7°씩) */ /* c1249: 100° → 90° (양옆 5°씩) */")
pathlib.Path('c1251_patch.py').write_text('C1251_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
