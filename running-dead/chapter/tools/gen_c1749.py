# c1749: 자동차 테스트 창고 — 문과 양옆 벽이 다 부서지면 문 위 벽도 같이 무너진다 (공중에 떠 있던 것)
import io
S = io.open('c1748.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("    chCtSight(B); B.navDirty = true; visDirty = true; chCtHouseTick(B);\n", """    for (const S of B.ctS) { const L = S.lin; if (!L || L.dead || !S.door.dead || S.P.some((P) => P !== L && !P.dead && (Math.abs(P.b - L.a) < 1e-6 || Math.abs(P.a - L.b) < 1e-6))) continue;   // c1749: 받쳐 주는 문 · 양옆 벽이 다 없어지면 문 위 벽도 무너진다
      L.dead = true; const f = S.door.foot; dust(f.x, f.z, 18, 1.8); debris(f.x, f.z, 18, [0xf3e7d0, 0xb7a08a, 0x4c5874], 0.225, 6); }
    chCtSight(B); B.navDirty = true; visDirty = true; chCtHouseTick(B);
""")
rep("if (!op.some(([a, b]) => (a === u || b === u) && !(a === p && b === q)))", "if (!op.some(([a, b]) => (Math.abs(a - u) < 1e-6 || Math.abs(b - u) < 1e-6) && !(Math.abs(a - p) < 1e-6 && Math.abs(b - q) < 1e-6)))")   # 뚫린 자리 둘이 맞닿은 곳에 문설주가 남아 시야를 가리던 것
io.open('c1749_patch.py', 'w', encoding='utf-8').write('C1749_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
