import pathlib
s = pathlib.Path('c1153.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, a; R.append((a, b))
rep("else if (w.kind === 'gtruck') chBossSpawn(w.seg, 'gtruck');", "else if (w.kind === 'gtruck') { chBossSpawn(w.seg, 'gtruck'); chBossSpawn(w.seg, 'gtruck'); }   /* c1154: 건트럭 2대 */")
rep("car.gt = true; car.massK = 1; car.hpK *= 0.8 * 0.8 * 0.75", "car.gt = true; car.massK = 1; car.hpK *= 0.6 /* c1154: 2대라 체력 60% */ * 0.8 * 0.8 * 0.75")
rep("const hf = !!c.dozer;", "const hf = !!c.dozer || !!c.gt /* c1154: 건트럭도 2대 — 대당 절반 */;")
rep("e: ['건트럭', '터렛을", "e: ['건트럭 2대', '터렛을")
pathlib.Path('c1154_patch.py').write_text('C1154_R = ' + repr(R) + '\n'); print('GEN_OK')
