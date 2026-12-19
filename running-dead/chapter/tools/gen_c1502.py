import pathlib
s = pathlib.Path('c1501.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 잔류제 20 · 30 · 40 · 50%를 타입 A에도 (장비는 어디서나 같은 값)
rep("key === 'linger' && (CH_TYPEB || CH_LIM) /* c1501: 잔류제 20 · 30 · 40 · 50% (타입 B · 한계 도전) */ ?",
    "key === 'linger' /* c1502: 타입 A도 같이 · c1501: 잔류제 20 · 30 · 40 · 50% */ ?")
rep("1 + gE('linger') / 100 /* c1313: 17.5 · 35 · 52.5 · 70% */", "1 + gE('linger') / 100 /* c1502: 20 · 30 · 40 · 50% (전 c1313: 17.5 · 35 · 52.5 · 70%) */")
# ── 백과사전 쿨타임 -20 · -26.7 · -33.3 · -40% (전 c1313: 12.5 · 25 · 37.5 · 50%) · 어디서나 같은 값
rep("  const gV = (key, st) => key === 'linger'",
    "  const gV = (key, st) => key === 'book' /* c1502: 백과사전 20 · 26.7 · 33.3 · 40% */ ? (st >= 1 ? 20 + 20 * (Math.min(4, st) - 1) / 3 : 0) : key === 'linger'")
rep("gE('book') / 100 /* c1313: 12.5 · 25 · 37.5 · 50% */", "gE('book') / 100 /* c1502: 20 · 26.7 · 33.3 · 40% (전 c1313: 12.5 · 25 · 37.5 · 50%) */")
pathlib.Path('c1502_patch.py').write_text('C1502_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
