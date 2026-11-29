import pathlib
s = pathlib.Path('c649.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c650: 보스를 잡은 뒤 클리어 = 출동 군인 + 출동 경찰(경보 출동 · 걸어서 · 경찰차)까지 전부. 보스가 죽은 뒤로는 경찰 출동 없음
rep("    chCopTick();   // c189\n", "    chCopTick();   // c189\n    if (CH_RUN && chSf.bossOut && !chBossAlive()) return;   // c650: 보스가 죽은 뒤로는 출동 없음\n")
rep("        const c = addCitizen(x, z, null, 'police'); c.calls.push(site.clone()); c.met = true;", "        const c = addCitizen(x, z, null, 'police'); c.calls.push(site.clone()); c.met = true; c.disp = true;   /* c650: 출동 경찰 */")
rep("addCar(q.x, q.z, Math.atan2(site.y - q.z, site.x - q.x), site, k); left -= k; continue; }", "addCar(q.x, q.z, Math.atan2(site.y - q.z, site.x - q.x), site, k); cars[cars.length - 1].disp = true; left -= k; continue; }   /* c650 */")
rep("'police');\n      if (CHAPTER) { (car.crew = car.crew || []).push(c); c.met = true; }   // c47", "'police');\n      if (CHAPTER) { (car.crew = car.crew || []).push(c); c.met = true; if (car.disp) c.disp = true; }   // c650 · c47")
rep("!bodies.some((b) => b.kind === 'citizen' && (b.tkU || b.cvy))) chSf.won = true;", "!bodies.some((b) => b.kind === 'citizen' && (b.tkU || b.cvy || b.disp)) && !cars.some((c) => c.disp && !c.wreck && c.state !== 'parked')) chSf.won = true;   /* c650: 출동 경찰도 */")
rep("const n = bodies.filter((b) => b.kind === 'citizen' && (b.tkU || b.cvy)).length", "const n = bodies.filter((b) => b.kind === 'citizen' && (b.tkU || b.cvy || (b.disp && !chBossAlive()))).length + cars.filter((c) => c.disp && !c.wreck && c.state !== 'parked' && !chBossAlive()).length")
rep("      for (const b of bodies) if (b.kind === 'citizen' && b.cvy) P.push([b.foot.x, b.foot.z]);", "      for (const b of bodies) if (b.kind === 'citizen' && (b.cvy || ((b.tkU || b.disp) && !chBossAlive()))) P.push([b.foot.x, b.foot.z]);   /* c650: 보스를 잡은 뒤엔 남은 군인 · 경찰도 미니맵에 */")
pathlib.Path('c650_patch.py').write_text('C650_R = ' + repr(R) + '\n')
print(len(R))
