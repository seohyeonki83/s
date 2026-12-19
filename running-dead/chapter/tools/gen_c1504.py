import pathlib
s = pathlib.Path('c1503.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# ── 한계 도전 기록 = 완전히 다 잡은 웨이브 중 가장 높은 것 (전: 아래부터 빠짐없이 깬 데까지라서, 아래 웨이브를 남기고 위만 잡으면 기록은 안 오르고 보상만 받았다)
rep("chLim.done.add(w); while (chLim.done.has(chLim.clr + 1)) chLim.clr++;",
    "chLim.done.add(w); chLim.clr = Math.max(chLim.clr, w) /* c1504: 다 잡은 가장 높은 웨이브 */;")
pathlib.Path('c1504_patch.py').write_text('C1504_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
