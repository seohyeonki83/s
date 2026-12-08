import pathlib
s = pathlib.Path('c1195.mjs').read_text()
R = [
 ("const cd = an >= 40 ? 20 : 25;", "const cd = an >= 40 ? 18 : 23;   /* c1196: 23초 · 40마리 이상 18초 */"),
 ("if (!chRbOn) { chRbOn = true; chRbT = 0; }", "if (!chRbOn) { chRbOn = true; chRbT = cd; chRoboOut(2); return; }   /* c1196: 30마리 처음 되면 2대 · 그 뒤 루프는 1대 */"),
]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1196_patch.py').write_text('C1196_R = ' + repr(R) + '\n'); print('GEN_OK')
