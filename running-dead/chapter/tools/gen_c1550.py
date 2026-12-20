import pathlib
s = pathlib.Path('c1549.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 집 군인 — 0~1명 (반반) · 그 집에 묶어 둔다 (안 묶으면 경찰처럼 시작하자마자 나를 쫓아 나온다) ─────────────
a = "if (B.type === 'house') for (let i = 0, n = 1 + (Math.random() < 0.5 ? 1 : 0); i < n; i++) inPut(B, 'soldier');   /* c1547: 집마다 군인 1~2명 반드시 */"
rep(a, "if (B.type === 'house' && Math.random() < 0.5) inPut(B, 'soldier').post = B;   /* c1550: 집마다 군인 0~1명 · 그 집 붙박이 (전: 1~2명 · 안 묶여서 시작하자마자 몰려왔다) */")
pathlib.Path('c1550_patch.py').write_text('C1550_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
