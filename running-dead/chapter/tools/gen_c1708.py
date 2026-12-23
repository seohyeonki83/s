# c1708: 마을 · 대도시 길거리 — 땅에 안 박힌 사물은 밀리게 (무게 · 체력은 그대로)
import io
S = io.open('c1707.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("  let chHotOut = null;\n", """  let chHotOut = null;
  const CH_OUT_MV = new Set(CH_TYPEA || CH_TYPEE ? ['pile', 'mixer', 'toilet', 'csign', 'bench', 'booth', 'postbox', 'bookdrop'].concat(CH_TYPEE ? ['mailbox'] : []) : []);   // c1708: 박혀 있다가 밀리게 바뀐 것 (대도시 mailbox = 신문함 · 마을 우편함은 박힌 그대로)
""")
rep("b.fixed = !!P.fix; b.inv = !!(P.inv || inv);", "const mv = CH_OUT_MV.has(t); b.fixed = !!P.fix && !mv; b.inv = !!((P.inv && !mv) || inv);   /* c1708 */")
rep("chOutProps.push(b); if (P.r > 0.6) chBigOut.push(b);", "chOutProps.push(b); if (P.r > 0.6 && b.fixed) chBigOut.push(b);")
rep("if (P && P.r > 0.6) chBigOut.push(p); } }", "if (P && P.r > 0.6 && p.fixed) chBigOut.push(p); } }")
io.open('c1708_patch.py', 'w', encoding='utf-8').write('C1708_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
