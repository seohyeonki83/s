import pathlib
s = pathlib.Path('c1618.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# 1) 보스 차 어그로(건바이크 · 건트럭 …)가 보물상자 · 강화제 박스보다 무조건 먼저이던 것 → 가까운 쪽 (치던 박스는 붙잡는다)
rep("(meLk === ob || ob === bAg || !sf || objGap(ob, z) < Math.hypot(sf.foot.x - z.foot.x, sf.foot.z - z.foot.z) - sf.r)) { fightObj(z, ob, dt);",
    "(meLk === ob || (ob === bAg && !CHAPTER) || (!sf || (!(CHAPTER && ob === bAg && meLk === sf) && objGap(ob, z) < Math.hypot(sf.foot.x - z.foot.x, sf.foot.z - z.foot.z) - sf.r)))) /* c1619: 보스 차 어그로도 박스와 가까운 쪽 · 치던 박스는 붙잡는다 */ { fightObj(z, ob, dt);")
# 2) 스테이지 맵 타입 — 1스테이지 = A 고정 · 대보스 빼고 쭉 나열해서 타입 수만큼 묶음마다 전부 한 번씩 (순서만 랜덤)
rep("  const chBrGen = (ch) => {",
    "  const chMtFill = (col, ch, fx) => {   /* c1619: 맵 타입 — 대보스 빼고 쭉 나열 · 타입 수(CH_MAP_T)만큼 묶음마다 전부 한 번씩 순서만 랜덤 · 맨 처음 스테이지 = 첫 타입(A) 고정 · 묶음 경계도 연달아 같은 타입 없음 */\n"
    "    const T = CH_MAP_T, K = T.length, S = CH_SV.mtS || (CH_SV.mtS = []), g0 = ((ch || 1) - 1) * 8;\n"
    "    for (let c = 1; c <= 8; c++) S[g0 + c - 1] = fx(c) ? col[c].t : null;\n"
    "    for (let c = 1; c <= 8; c++) { const g = g0 + c - 1; if (fx(c)) continue; if (g === 0) { S[0] = col[c].t = T[0]; continue; }\n"
    "      const b0 = g - g % K, used = new Set(); for (let i = b0; i < b0 + K; i++) if (i !== g && S[i]) used.add(S[i]);\n"
    "      const nb = (t) => t !== S[g - 1] && t !== S[g + 1]; let C = T.filter((t) => !used.has(t) && nb(t)); if (!C.length) C = T.filter((t) => !used.has(t)); if (!C.length) C = T.filter(nb); if (!C.length) C = T.slice();\n"
    "      S[g] = col[c].t = C[Math.floor(Math.random() * C.length)]; } };\n"
    "  const chBrGen = (ch) => {")
rep("for (let c = 1; c <= 8; c++) { const T = CH_MAP_T.filter((t) => c === 1 || t !== col[c - 1].t); col[c].t = T[Math.floor(Math.random() * T.length)]; /* c1515: A · B · C 중 랜덤 — 바로 앞 칸과 같은 타입은 안 나온다 */ col[c].n = ((c - 1) % 4) + 1; }",
    "for (let c = 1; c <= 8; c++) col[c].n = ((c - 1) % 4) + 1; chMtFill(col, ch, () => false);   /* c1619 */")
rep("return { ch, col, E, sp, spv: 5, pk: {}, got: {}, last: '1_1' }; };", "return { ch, col, E, sp, spv: 5, tv: 2 /* c1619 */, pk: {}, got: {}, last: '1_1' }; };")
rep("B.col[c].t = T[Math.floor(Math.random() * T.length)]; } B.tv = 1; chSave(); }",
    "B.col[c].t = T[Math.floor(Math.random() * T.length)]; } B.tv = 1; chSave(); }\n"
    "    if (!(CH_SV.br.tv >= 2)) { const B = CH_SV.br, fx = (c) => B.pk[c] !== undefined || B.col[c].L.some((l) => ['e', 'n', 'h'].some((q) => CH_SV.clr['b' + B.ch + '_' + c + '_' + l + q])); chMtFill(B.col, B.ch, fx); B.tv = 2; chSave(); }   /* c1619: 이미 있는 지도 — 고르지도 깨지도 않은 칸만 새 규칙으로 */")
pathlib.Path('c1619_patch.py').write_text('C1619_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
