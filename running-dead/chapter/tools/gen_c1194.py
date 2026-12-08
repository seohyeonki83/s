import pathlib
s = pathlib.Path('c1193.mjs').read_text()
R = [("function chDispReset() { chDispT = -1; chDispStage = 0;", "function chDispReset() { chDispT = -1; chDispStage = 0; chRbT = 0; chRbOn = false; chRb10 = false; chRb20 = false; /* c1194: 군사 로봇 출동 기록도 판마다 처음부터 */")]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1194_patch.py').write_text('C1194_R = ' + repr(R) + '\n'); print('GEN_OK')
