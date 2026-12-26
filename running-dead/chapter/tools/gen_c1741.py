# c1741: 자동차 테스트 — 돌리지 않은 창고 4채 더 (가로 2 · 세로 2). 가로로 놓인 건 문이 긴 쪽 벽에 있다 (문이 옆을 보면 선으로만 보여서)
import io
S = io.open('c1740.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("[-1, 14.8, -50]];", "[-1, 14.8, -50], [14, -13, 0, 's'], [-14, -14, 90], [14, 14, 180, 's'], [-14.5, 14.5, -90]];   /* c1741: 뒤 4채 = 안 돌린 것 · 's' = 문이 긴 쪽 벽 */")
rep("function chCtHouse([X, Z, deg]) {", "function chCtHouse([X, Z, deg, ds = 'e']) {\n    const sh = ds === 'e' ? 'w' : 'n';   // c1741: 문 있는 벽 · 선반 있는 벽 (문 맞은편)")
rep("if (id === 'n' || id === 's') for (const u of [-2, 0, 2])", "if (id !== sh && (id === 'n' || id === 's')) for (const u of id === ds ? [-2.4, 2.4] : [-2, 0, 2])")
rep("if (id === 'w') { for (const y of [0.55, 1.2])", "if (id === sh) { for (const y of [0.55, 1.2])")
rep("[3.9, 1.28, 0.5]]) crate(r, x, y, s, ki); }", "[3.9, 1.28, 0.5]]) crate(r, x * D / (H.W + 2 * T), y, s, ki); }")
rep("else if (id !== 'e') for (const u of [-2, 0, 2])", "else if (id === 'n' || id === 's') for (const u of id === ds ? [-2.4, 2.4] : [-2, 0, 2])")
rep("of id === 'e' ? [[-len / 2, -h2]", "of id === ds ? [[-len / 2, -h2]")
rep("      if (id === 'e') {   // 문", "      if (id === ds) {   // 문")
rep("[cx, cz] = W2(d, 0), L = { side: 'e',", "[cx, cz] = W2(S.nx * d, S.nz * d), L = { side: id,")
rep("[[0.55, 0.55, H.L - 1.1, 0.08], [0.55, H.W", "[ds === 'e' ? [0.55, 0.55, H.L - 1.1, 0.08] : [H.L - 0.63, 0.55, 0.08, H.W - 1.1], [0.55, H.W")   # 노란 선은 문 쪽만 비운다
i = S.index("strip(d - 0.275, d + 0.275, -h2, h2,"); j = S.index("-0.49);", i) + 7; o = S[i:j]
rep(o, "{ const q = " + o.replace("d - 0.275, d + 0.275", "-0.275, 0.275") + " q.position.x = cx; q.position.z = cz; q.rotation.y -= Math.atan2(S.nz, S.nx); }")
io.open('c1741_patch.py', 'w', encoding='utf-8').write('C1741_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
