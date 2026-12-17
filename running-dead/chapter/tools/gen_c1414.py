import pathlib
s = pathlib.Path('c1413.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_MAC.filter((k) => k !== 'drone')), G = chLimMakeG(T, null, CH_TB_SQ_P)", "CH_LIM_MAC.filter((k) => k !== 'drone' && k !== 'sg' /* c1414: 진압 로봇 빼기 */)), G = chLimMakeG(T, null, CH_TB_SQ_P)")
rep("const c = addCitizen(x, z, square(x, z), t === 'red' || t === 'orange' ? 'attacker' : t === 'sg' ? 'police' : t); if (t === 'red') chVig(c); else if (t === 'sg') chMakeSg(c);", "const nm = chNoMix; chNoMix = true; const c = addCitizen(x, z, square(x, z), t === 'red' || t === 'orange' ? 'attacker' : t === 'sg' ? 'police' : t); chNoMix = nm; if (t === 'red') chVig(c); else if (t === 'sg') chMakeSg(c);   /* c1414: 경찰이 진압 로봇으로 섞여 바뀌지 않게 */")
rep("k !== 'orange' && k !== 'red' /* c1396 */).concat(", "k !== 'orange' && k !== 'red' /* c1396 */ && k !== 'police' /* c1414: 경찰 빼기 */).concat(")
import pathlib; pathlib.Path('c1414_patch.py').write_text('C1414_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
