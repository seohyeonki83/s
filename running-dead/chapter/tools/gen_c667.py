import pathlib, json
s = pathlib.Path('c666.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c667: 챕터 2(거점 맵) — 도시 구역을 폭 34칸(51칸의 3분의 2)으로 새로 짰다 (tools/map_b2.py → map_b2.json). 밀집도는 그대로, 건물 수는 3분의 2
#   · 랜드마크는 '자리'만 있다 (큰 구역 2 · 작은 구역 1 = 한 판에 3곳) — 판마다 9종을 섞어 자리마다 하나씩. 자리가 종류보다 적으니 못 나오는 종류가 생기고, 겹치지는 않는다
#   · 군사기지(북쪽)는 그대로 25 × 50칸
import os
SRC = json.load(open('b2/map_b2.json' if os.path.exists('b2/map_b2.json') else 'map_b2.json'))
J = json.dumps(SRC, ensure_ascii=False, separators=(',', ':'))
rep("  const CH_SEED = CH_MAIN ? (window.__seed !== undefined", "  const CH_BSRC = " + J + ";   /* c667: 챕터 2 전용 좁은 구역 (폭 34칸) — tools/map_b2.py 가 만든다. slots = 랜드마크 자리 (종류별 건물 · 방 · 사물) */\n  const CH_SEED = CH_MAIN ? (window.__seed !== undefined")
rep("CH_MAIN ? (CH_TYPEB ? chWorldGenB(CH_BIGMAP, CH_SEED) : chWorldGen(CH_BIGMAP, CH_SEED))", "CH_MAIN ? (CH_TYPEB ? chWorldGenB(CH_BSRC, CH_SEED)   /* c667 */ : chWorldGen(CH_BIGMAP, CH_SEED))")
rep("const NS0 = Math.sqrt(0.7 * SRC[2].w * SRC[2].h), NW = Math.round(NS0 * 2 / 3), NH = Math.round(NS0 * 1.3);", "const NW = 25, NH = 50;   /* c667: 군사기지 크기는 그대로 (전엔 작은 단락 넓이에서 계산했다 = 25 × 50) */")
rep("    const u = (N.x0 + N.x1) / 2 + (rnd() - 0.5) * 4;\n",
    "    const u = (N.x0 + N.x1) / 2 + (rnd() - 0.5) * 4;\n"
    "    const lmPick = [];\n"
    "    if (M.slots) {   // c667: 랜드마크 자리 — 종류를 섞어 자리마다 하나씩 (자리가 종류보다 적으면 못 나오는 종류가 생긴다 · 겹치는 건 자리가 더 많을 때뿐)\n"
    "      const T = Object.keys(M.slots[0].v); for (let i = T.length - 1; i > 0; i--) { const j = ri(i + 1); [T[i], T[j]] = [T[j], T[i]]; }\n"
    "      const b2 = M.b.slice(), p2 = M.props.slice(); let k = 0;\n"
    "      for (const S of M.slots) { if (S.zone !== big.si && S.zone !== small.si) continue; const t = T[k++ % T.length], V = S.v[t], base = b2.length; lmPick.push(t);\n"
    "        for (const q of V.b) b2.push(q.parent !== undefined ? Object.assign({}, q, { parent: base + q.parent }) : q);\n"
    "        for (const p of V.p) p2.push(p); }\n"
    "      M = Object.assign({}, M, { b: b2, props: p2 });\n"
    "    }\n")
rep("    out.passW = M.passW * 1.5; out.startZ = [2];", "    out.passW = M.passW * 1.5; out.startZ = [2]; out.lm = lmPick;")
pathlib.Path('c667_patch.py').write_text('C667_R = ' + repr(R) + '\n')
print(len(R))
