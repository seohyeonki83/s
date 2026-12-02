import pathlib, re
s = pathlib.Path('c830.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]

# ══ c831: 저격총에 맞으면 카메라가 맞은 방향(총알이 날아온 방향)으로 일자로 흔들린다 — 밀렸다 돌아오며 앞뒤로 출렁 ══
rep("let chShA = 0, chShT = 0, chShD = 9;", "let chShA = 0, chShT = 0, chShD = 9, chShX = 0, chShZ = 0, chShP = 0;   /* c831: 방향 (0이면 사방) · 위상 */")
rep("if (a > chShA) { chShA = a; chShD = ", "if (a > chShA) { chShX = chShZ = 0; chShA = a; chShD = ")
rep("    if (CHAPTER && v === me && a && a.sniper) chShake('n');   /* c822: 저격총에 맞으면 */",
    "    if (CHAPTER && v === me && a && a.sniper) { chShake('n'); const dx = me.foot.x - a.foot.x, dz = me.foot.z - a.foot.z, l = Math.hypot(dx, dz) || 1; if (chShA >= 0.6) { chShX = dx / l; chShZ = dz / l; chShP = 0; } }   /* c831: 저격 — 맞은 방향으로 일자 흔들림 · c822 */")
rep("chShA *= Math.exp(-d * chShD);   /* c825 */ camera.position.x += (Math.random() * 2 - 1) * chShA; camera.position.z += (Math.random() * 2 - 1) * chShA * 0.7; }",
    "chShA *= Math.exp(-d * chShD);   /* c825 */ if (chShX || chShZ) { chShP += d * 38; const o = Math.cos(chShP) * chShA; camera.position.x += chShX * o; camera.position.z += chShZ * o; } else { camera.position.x += (Math.random() * 2 - 1) * chShA; camera.position.z += (Math.random() * 2 - 1) * chShA * 0.7; } }   /* c831 */")
pathlib.Path('c831_patch.py').write_text('C831_R = ' + repr(R) + '\n')
print(len(R))
