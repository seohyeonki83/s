import pathlib, re
s = pathlib.Path('c791.mjs').read_text()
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


# ══ c792: 철창 방에 걸친 바깥 문 — 철창 쪽 몫을 잘라 낸다 (문은 철창 밖 홀 쪽에만 · 철창에 붙은 벽은 안 부서진다) ══
rep("    const jailS = chRooms.filter((R) => R.type === 'jail').flatMap((J) => J.walls);",
    "    for (const B of buildings) { if (B.parent || !B.side || !(B.rooms || []).some((J) => J.type === 'jail')) continue;   /* c792: 철창에 걸친 바깥 문은 철창 밖 몫만 남긴다 (너무 좁으면 닫는다 · 정문은 안 닫는다) */\n"
    "      for (const J of B.rooms.filter((Q) => Q.type === 'jail')) for (const L of B.locks) { const w = L.w || DOOR, hz = L.side === 'n' || L.side === 's', c = hz ? L.cx : L.cz, k = hz ? L.cz : L.cx;\n"
    "        if (!(hz ? Math.abs(k - J.z0) < 0.05 || Math.abs(k - J.z1) < 0.05 : Math.abs(k - J.x0) < 0.05 || Math.abs(k - J.x1) < 0.05)) continue;\n"
    "        const jl = (hz ? J.x0 : J.z0) - 0.15, jh = (hz ? J.x1 : J.z1) + 0.15, a = c - w / 2, b = c + w / 2; if (b <= jl || a >= jh) continue;\n"
    "        const P = b - Math.max(a, jh) > Math.min(b, jl) - a ? [Math.max(a, jh), b] : [a, Math.min(b, jl)], nw = P[1] - P[0];\n"
    "        if (nw < 1.2 && !L.front) { L.merged = true; L.jailCut = true; continue; } L.w = Math.max(1.2, nw); const nc = (P[0] + P[1]) / 2; if (hz) L.cx = nc; else L.cz = nc; L.jailCut = true; } }\n"
    "    const jailS = chRooms.filter((R) => R.type === 'jail').flatMap((J) => J.walls);")
pathlib.Path('c792_patch.py').write_text('C792_R = ' + repr(R) + '\n')
print(len(R))
