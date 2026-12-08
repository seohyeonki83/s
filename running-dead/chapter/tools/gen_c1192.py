import pathlib
s = pathlib.Path('c1191.mjs').read_text()
R = [("const CH_MOP_T = 60;   /* c1004", "const CH_MOP_T = 30;   /* c1192: 30초 · c1004")]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1192_patch.py').write_text('C1192_R = ' + repr(R) + '\n'); print('GEN_OK')
