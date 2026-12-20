import pathlib
s = pathlib.Path('c1579.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
a = s.index("      if (L.length && (C.sp -= dt) <= 0) {")
b = s.index("\n", s.index("C.sp += [0, 15, 20, 25, 30][L.length]", a))
old = s[a:b]
assert old.endswith("; } }"), old[-30:]
new = ("      { const K = C.dn >= 3 ? 0.8 * Math.pow(0.9, Math.floor((C.T - (C.t1 ??= C.T)) / 30)) /* c1580: 마지막 하나 — 30초마다 10%씩 계속 빨라진다 */ : [1, 0.9, 0.85][C.dn] /* c1580: 공장이 하나 터질 때마다 10 · 15 · 20% 빨라진다 */;   /* c1580: 공장마다 30초 주기 · 10초 터울 · 한 번에 1.5초 간격으로 3번 (시간이 지나도 안 빨라진다) */\n"
       "        for (const M of L) { if (M.tcW === undefined) M.tcW = C.fac.indexOf(M) * 10; if ((M.tcW -= dt) <= 0) { M.tcW += 30 * K; M.tcB = 3; M.tcBt = 0; }\n"
       "          if (M.tcB > 0 && (M.tcBt -= dt) <= 0) { M.tcB--; M.tcBt = 1.5; chTcDispatch(M); } } } }")
R.append((old, new))
pathlib.Path('c1580_patch.py').write_text('C1580_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
