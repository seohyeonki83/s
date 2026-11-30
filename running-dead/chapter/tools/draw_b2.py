# 새 구역 그림: python3 draw_b2.py <tools> <out.png> [종류,종류,…(자리 차례)] [배율]
import sys, os, math
sys.argv_keep = sys.argv[:]; out = sys.argv[2]; pick = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] else None; S = float(sys.argv[4]) if len(sys.argv) > 4 else 9
sys.argv = [sys.argv[0], sys.argv[1]]
import importlib.util
spec = importlib.util.spec_from_file_location('map_b2', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'map_b2.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from PIL import Image, ImageDraw
x0, z0, x1, z1 = -2, -2, 186, 84
im = Image.new('RGB', (int((x1 - x0) * S), int((z1 - z0) * S)), (70, 100, 62)); dr = ImageDraw.Draw(im)
P = lambda x, z: ((x - x0) * S, (z - z0) * S)
R = lambda r, **k: dr.rectangle([P(r[0], r[1]), P(r[2], r[3])], **k)
for z in m.ZONES: R(z, fill=(150, 150, 150))
for l in m.LOTS: R(l, fill=(172, 166, 150))
AC = dict(park=(96, 150, 84), gas=(190, 190, 186), court=(196, 120, 80), site=(150, 120, 86))
for a in m.AREAS:
    R(a['r'], fill=AC[a['k']])
    if 'can' in a: R(a['can'], outline=(200, 40, 40), width=2)
for r in m.ROADS: R(r, fill=(120, 120, 120))
COL = {'house': (45, 42, 40), 'store': (125, 110, 90), 'bank': (46, 158, 91), 'police': (59, 111, 212), 'fire': (226, 69, 44), 'mart': (240, 138, 36), 'hospital': (244, 244, 246),
       'army': (91, 107, 47), 'library': (139, 90, 43), 'conv': (24, 166, 166), 'gym': (176, 64, 143)}
def drawb(b):
    r = m.rect(b)
    if b['t'] in ('room', 'jail'): R(r, outline=(255, 255, 255) if b['t'] == 'room' else (255, 80, 80)); return
    c = (150, 40, 34) if b.get('gas') else COL[b['t']]
    R(r, fill=c, outline=(0, 0, 0))
    d = m.door_box(b); R(d, outline=(255, 220, 60))
    f = m.front(b)
    if f: R(f, outline=(120, 220, 255))
    nx, nz = {'n': (0, -1), 's': (0, 1), 'w': (-1, 0), 'e': (1, 0)}[b['doors'][0]]; cx, cz = b['x'] + nx * b['w'] / 2, b['z'] + nz * b['d'] / 2
    dr.line([P(cx - abs(nz) * 1.3, cz - abs(nx) * 1.3), P(cx + abs(nz) * 1.3, cz + abs(nx) * 1.3)], fill=(255, 220, 60), width=4)
    if b.get('sideK') is not None and not b.get('garage'):
        cand = [q for q in 'nesw' if q not in b['doors']]; s = cand[b['sideK'] % len(cand)]
        nx, nz = {'n': (0, -1), 's': (0, 1), 'w': (-1, 0), 'e': (1, 0)}[s]; cx, cz = b['x'] + nx * b['w'] / 2, b['z'] + nz * b['d'] / 2
        dr.line([P(cx - abs(nz) * 0.7, cz - abs(nx) * 0.7), P(cx + abs(nz) * 0.7, cz + abs(nx) * 0.7)], fill=(255, 140, 220), width=4)
    for o in b.get('open', []):
        nx, nz = {'n': (0, -1), 's': (0, 1), 'w': (-1, 0), 'e': (1, 0)}[o]; cx, cz = b['x'] + nx * b['w'] / 2, b['z'] + nz * b['d'] / 2
        dr.line([P(cx - abs(nz) * b['w'] / 2, cz - abs(nx) * b['d'] / 2), P(cx + abs(nz) * b['w'] / 2, cz + abs(nx) * b['d'] / 2)], fill=(90, 255, 120), width=4)
    dr.text((P(r[0], r[1])[0] + 3, P(r[0], r[1])[1] + 2), b['t'][:4], fill=(255, 255, 255) if sum(c) < 500 else (0, 0, 0))
for b in m.B: drawb(b)
for si, sl in enumerate(m.SLOTS):
    R(sl['r'], outline=(255, 255, 0), width=1)
    t = pick[si % len(pick)] if pick else m.LMT[si % len(m.LMT)]
    for b in m.VAR[si][t]: drawb(b)
PROPS = getattr(m, 'PROPS', [])
PC = dict(lamp=(255, 240, 150), tlight=(60, 220, 90), bench=(150, 90, 40), cone=(255, 120, 20), pump=(230, 40, 40), pillar=(90, 90, 90), fountain=(120, 200, 255), statue=(200, 200, 210), hoop=(255, 90, 30))
def drawp(p, col=None):
    t, x, z = p[:3]; r = m.PR.get(t, .3); dr.ellipse([P(x - r, z - r), P(x + r, z + r)], fill=col or PC.get(t, (240, 60, 200)), outline=(0, 0, 0))
    if S >= 13: dr.text((P(x, z)[0] + r * S + 1, P(x, z)[1] - 5), t[:5], fill=(255, 255, 255))
for p in PROPS: drawp(p)
for si, sl in enumerate(m.SLOTS):
    t = pick[si % len(pick)] if pick else m.LMT[si % len(m.LMT)]
    for p in getattr(m, 'VPROPS', [{} for _ in m.SLOTS])[si].get(t, []): drawp(p, (255, 255, 120))
for sp in getattr(m, 'SPOTS', []):
    if 'at' in sp: x, z = sp['at']; rr = sp.get('rad', 0.5)
    else: x, z, rr = sp['ring'][0], sp['ring'][1], sp['ring'][3]
    dr.ellipse([P(x - rr, z - rr), P(x + rr, z + rr)], outline=(255, 255, 0), width=2)
for f in getattr(m, 'FUEL', []):
    for x, z, h in f['slots']: R([x - .55, z - 1.0, x + .55, z + 1.0], outline=(0, 0, 255), width=1)
g = 10
for zi, Z in enumerate(m.ZONES):
    for x in range(0, 35, g): dr.text((P(Z[0] + x, -1.6)[0], 2), str(x), fill=(255, 255, 0)); dr.line([P(Z[0] + x, 0), P(Z[0] + x, Z[3])], fill=(100, 100, 100), width=1)
    for z in range(0, int(Z[3]) + 1, g): dr.line([P(Z[0], z), P(Z[2], z)], fill=(100, 100, 100), width=1); dr.text((P(Z[0], z)[0] - 16, P(Z[0], z)[1] - 5), str(z), fill=(255, 255, 0))
im.save(out); print(out, im.size, 'bad', len(m.BAD))
