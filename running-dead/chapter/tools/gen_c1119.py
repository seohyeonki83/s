import pathlib
s = pathlib.Path('c1118.mjs').read_text()
A = "const SG_ARC = Math.PI * 90 / 180;"
B = "* 1.2 /* c1025: 진압 로봇 20% ↑ */ / (CH_EMUL * CH_E7);"
for x in (A, B): assert s.count(x) == 1, x
R = [(A, "const SG_ARC = Math.PI * 100 / 180 /* c1119: 90° → 100° (양옆 5°씩) */;"),
     (B, "* 1.2 /* c1025: 진압 로봇 20% ↑ */ * 1.05 /* c1119: 5% ↑ */ / (CH_EMUL * CH_E7);")]
pathlib.Path('c1119_patch.py').write_text('C1119_R = ' + repr(R) + '\n'); print('GEN_OK')
