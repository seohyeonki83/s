import pathlib
s = pathlib.Path('c1192.mjs').read_text()
R = [
 ("car.dashAt = rand(10 * 2 / 3, 15 * 2 / 3) / (car.dozer ? 1.5 * 1.5 /* c1124: 불도저 돌진 뒤 쉬는 시간 1/3 ↓ */ : 1); }",
  "car.dashAt = rand(2, 3) /* c1193: 불도저 · 장갑차 돌진 뒤 쉬는 시간 2~3초 (c1124: 불도저 1/3 ↓) */; }"),
 ("car.dzl = true; car.massK = 2 * 1.2;", "car.dzl = true; car.massK = 3 /* c1193: 장갑차 미는 힘 3 */;"),
]
for a,_ in R: assert s.count(a)==1, a
pathlib.Path('c1193_patch.py').write_text('C1193_R = ' + repr(R) + '\n'); print('GEN_OK')
