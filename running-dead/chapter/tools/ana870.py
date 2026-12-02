import json, sys, math
from collections import Counter, defaultdict
from PIL import Image, ImageDraw
f = sys.argv[1]; d = json.load(open(f)); P = [p for p in d['P'] if not p[4] and p[2] in 'WYORP']
R = float(sys.argv[2]) if len(sys.argv) > 2 else 12
# 바깥 사람마다: 반경 R 안의 바깥 사람 중 주황·빨강 수
import bisect
G = defaultdict(list)
for p in P: G[(int(p[0] // R), int(p[1] // R))].append(p)
def near(x, z):
    out = []
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for q in G.get((int(x // R) + i, int(z // R) + j), []):
                if (q[0] - x) ** 2 + (q[1] - z) ** 2 <= R * R: out.append(q)
    return out
bad = []
for p in P:
    if p[2] not in 'WY': continue
    N = near(p[0], p[1]); wy = sum(1 for q in N if q[2] in 'WY'); orr = sum(1 for q in N if q[2] in 'ORP')
    if wy >= 10 and orr == 0: bad.append(p)
print('outdoor', len(P), 'WY in pure-WY dense pockets (>=10 WY, 0 O/R within R=%g)' % R, len(bad), dict(Counter(q[3] or 'street' for q in bad)))
# 자리 종류별: 자리 사람의 주황·빨강 비율
S = defaultdict(Counter)
for p in P: S[p[3] or 'street'][p[2]] += 1
for k, c in S.items(): t = sum(c.values()); print(k, dict(c), 'O+R+P %.0f%%' % (100 * (c['O'] + c['R'] + c['P']) / t))
if len(sys.argv) > 3:
    xs = [z[0] for z in d['zones']] + [z[2] for z in d['zones']]; zs = [z[1] for z in d['zones']] + [z[3] for z in d['zones']]
    x0, x1, z0, z1 = min(xs), max(xs), min(zs), max(zs); K = 2
    im = Image.new('RGB', (int((x1 - x0) * K), int((z1 - z0) * K)), (24, 28, 34)); g = ImageDraw.Draw(im)
    T = lambda x, z: ((x - x0) * K, (z - z0) * K)
    for b in d['blds']: g.rectangle([T(b[0], b[1]), T(b[2], b[3])], outline=(60, 66, 78))
    col = {'W': (235, 235, 235), 'Y': (255, 207, 51), 'O': (255, 140, 26), 'R': (220, 40, 40), 'P': (150, 60, 230)}
    bs = set(map(tuple, bad))
    for p in P:
        x, z = T(p[0], p[1]); r = 2
        if tuple(p) in bs: g.ellipse([x - 5, z - 5, x + 5, z + 5], outline=(80, 200, 255))
        g.ellipse([x - r, z - r, x + r, z + r], fill=col[p[2]])
    im.save(sys.argv[3])
