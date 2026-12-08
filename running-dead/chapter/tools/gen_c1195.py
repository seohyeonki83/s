import pathlib
s = pathlib.Path('c1194.mjs').read_text()
R = [("if (CH_RUN && CH_DIF !== 'e') chRoboDisp(dt);   /* c1169 */", "if (CH_RUN) chRoboDisp(dt);   /* c1195: 쉬움도 · c1169 */")]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1195_patch.py').write_text('C1195_R = ' + repr(R) + '\n'); print('GEN_OK')
