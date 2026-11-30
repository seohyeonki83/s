import pathlib
s = pathlib.Path('c704.mjs').read_text()
R = []
def rep(a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); R.append((a, b))
# c705: 강화제 박스 2배 (그림 · 부딪힘 둘 다) — 체력은 그대로
rep("CH_PROP['ebM_' + k] = { r: 0.37, w: 0.83, h: 0.73, hits: 3.75 / 3, f: 0.9, bits: 'eb_' + k, px: [106, 94],", "CH_PROP['ebM_' + k] = { r: 0.74, w: 1.66, h: 1.46, hits: 3.75 / 3, f: 1.2, bits: 'eb_' + k, px: [212, 188],")
rep("CH_PROP['ebL_' + k] = { r: 0.53, w: 1.2, h: 1.03, hits: 3.75 * 2 / 3, f: 1.5, bits: 'eb_' + k, px: [154, 132],", "CH_PROP['ebL_' + k] = { r: 1.06, w: 2.4, h: 2.06, hits: 3.75 * 2 / 3, f: 2, bits: 'eb_' + k, px: [308, 264],")
rep("sw = big ? 12 : 9", "sw = Math.round(w * 0.085)")
pathlib.Path('c705_patch.py').write_text('C705_R = ' + repr(R) + '\n'); print(len(R))
