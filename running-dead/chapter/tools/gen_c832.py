import pathlib, re
s = pathlib.Path('c831.mjs').read_text()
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

# ══ c832: 폭발 흔들림(차 · 보스 · 주유기 · 산성피 · 로봇 · 터렛 · 드론)은 터진 곳과 나를 잇는 방향으로 일자 흔들림 · 차에 치일 때 · 자폭 스위치는 사방 ══
rep("if (a > chShA) { chShX = chShZ = 0; chShA = a; chShD = ", "if (a > chShA) { chShX = chShZ = 0; if (x !== undefined) { const dx = me.foot.x - x, dz = me.foot.z - z, l = Math.hypot(dx, dz); if (l > 0.05) { chShX = dx / l; chShZ = dz / l; chShP = 0; } }   /* c832: 터진 곳이 있으면 그 방향 일자 */ chShA = a; chShD = ")
pathlib.Path('c832_patch.py').write_text('C832_R = ' + repr(R) + '\n')
print(len(R))
