# c1713: 군사기지 시작 연출 — 1.5초 동안 공장마다 3마리씩 줄줄이 나와 아래로 전진 (카메라가 내려오면 사라진다)
import io
S = io.open('c1712.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("CH_TB_FADE = 0.35;", "CH_TB_FADE = 0.35, CH_TB_SHOWN = 3, CH_TB_SHOWG = 0.42, CH_TB_SHOWV = 4.2 /* c1713: 공장마다 몇 마리 · 나오는 간격(초) · 걸어 나가는 속도 */;")
rep("({ M, at: CH_TB_FADE + 0.12 + i * 0.12, c: null }))", "({ M, at: CH_TB_FADE + 0.08 + i * 0.08, cs: [] }))")
rep("u = t - q.at;", "u = t - q.at, n = q.cs.length, nx = n * CH_TB_SHOWG, pop = n ? u - (n - 1) * CH_TB_SHOWG : 9;")
rep("const M = q.M, work = t < q.at,", "const M = q.M, work = t < q.at + (CH_TB_SHOWN - 1) * CH_TB_SHOWG,")
rep("work ? 0.45 + 0.4 * Math.sin(t * 22) : u < 0.35 ? 1 : 0;", "pop < 0.2 ? 1 : work ? 0.45 + 0.4 * Math.sin(t * 22) : 0;")
rep("if (!work && !q.c) { const nm = chNoMix; chNoMix = true; const c = q.c = addCitizen(M.x, z0, square(M.x, z0), U.L.indexOf(q) % 2 ? 'robot' : 'soldier');", "if (n < CH_TB_SHOWN && u >= nx) { const nm = chNoMix; chNoMix = true; const c = addCitizen(M.x, z0, square(M.x, z0), (U.L.indexOf(q) + n) % 2 ? 'robot' : 'soldier'); q.cs.push(c);")
rep("if (q.c) q.c.foot.z = q.c.pz = z0 + Math.min(2.6, u * 2.4); }   // 문에서 앞으로 걸어 나온다", "q.cs.forEach((c, i) => { c.foot.z = c.pz = z0 + Math.max(0, u - i * CH_TB_SHOWG) * CH_TB_SHOWV; }); }   // 문에서 나와 아래로 계속 전진한다")
rep("const b = q.c; if (!b) continue;\n      for (const o of", "for (const b of q.cs) {\n      for (const o of")
rep("const k = bodies.indexOf(b); if (k >= 0) bodies.splice(k, 1); }\n  }\n  function chTbIntro", "const k = bodies.indexOf(b); if (k >= 0) bodies.splice(k, 1); } }\n  }\n  function chTbIntro")
io.open('c1713_patch.py', 'w', encoding='utf-8').write('C1713_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
