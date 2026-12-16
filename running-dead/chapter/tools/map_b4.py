# c1397: 타입 B 구역 가로 3분의 1 줄임 (30.6 → 20.4) — 배치는 map_b4_layout.py
# c1385: 타입 B(북상 맵) 구역 — 폭 30.6칸 (map_b2의 34칸에서 10% 줄임) · 아래는 map_b2.py와 같은 규칙
# c667: 챕터 2(거점 맵) 전용 좁은 구역 — 폭 34칸 (큰 맵 구역 51칸의 3분의 2). 큰 구역 2 (34 × 81.6) + 작은 구역 2 (34 × 40.8)
#   · 밀집도(구역 넓이당 건물 수 · 바닥 넓이)는 큰 맵과 같게 → 건물 수는 3분의 2
#   · 길: 네모 순환도로 + (큰 구역만) 가운데 가로 큰길. 세로 큰길은 없다 (블록 하나가 25칸 폭)
#   · 랜드마크는 '자리'만 정해 둔다 (큰 구역 2 · 작은 구역 1) — 판마다 9종 가운데 겹치지 않게 뽑아 채운다 (자리마다 종류별 건물 · 방 · 사물을 미리 만들어 둔다)
#   · 창고 · 집 · 주유소 · 공원 · 농구장 · 공사 현장 · 공터는 고정. 사물 규칙은 map_deco.py와 같다
import json, math, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = sys.argv[1] if len(sys.argv) > 1 else HERE
sys.path.insert(0, TOOLS)
from map_radii import PR, WH
BIG = json.load(open(os.path.join(TOOLS, 'map_m1.json')))
RW = BIG['ring']; r_ = RW / 2; W = 20.4; HB, HS = 81.6, 40.8; HW = 2.5
ZX = [0.0, 50.0, 100.0, 150.0]; ZH = [HB, HB, HS, HS]
ZONES = [[ZX[i], 0.0, ZX[i] + W, ZH[i]] for i in range(4)]
rect = lambda b: [b['x'] - b['w'] / 2, b['z'] - b['d'] / 2, b['x'] + b['w'] / 2, b['z'] + b['d'] / 2]
R2 = lambda v: round(v, 2)

# ── 길 ──
ROADS, AVE, NET = [], [], []
for zi, (x0, z0, x1, z1) in enumerate(ZONES):
    ROADS += [[x0, z0, x1, z0 + RW], [x0, z1 - RW, x1, z1], [x0, z0, x0 + RW, z1], [x1 - RW, z0, x1, z1]]
    L, R, T, Bm = x0 + r_, x1 - r_, z0 + r_, z1 - r_
    N = [[L, T], [R, T], [R, Bm], [L, Bm]]; E = []; ring = lambda a, b: E.append([a, b, r_, r_ / 2])
    ring(0, 1); ring(2, 3)
    if ZH[zi] > 60:
        hc = z0 + ZH[zi] / 2; ROADS.append([L, hc - HW, R, hc + HW]); AVE.append(dict(V=None, H=dict(c=hc, hw=HW, a=L, b=R)))
        N += [[L, hc], [R, hc]]; ring(1, 5); ring(5, 2); ring(3, 4); ring(4, 0); E.append([4, 5, HW, 1.25])
    else:
        AVE.append(dict(V=None, H=None)); ring(1, 2); ring(3, 0)
    NET.append(dict(nodes=[[R2(a), R2(b)] for a, b in N], edges=E))

# ── 건물 틀 (정문 = 남쪽 기준. 폭 × 깊이, 방은 가운데에서 본 자리) — 큰 맵 건물과 같은 꼴 ──
#   군부대 · 병원 · 마트는 짧은 벽에 정문 (깊은 건물), 나머지는 긴 벽에 정문
LM = dict(
    army=dict(w=6.87, d=9.58, side='w', rooms=[dict(t='room', x=1.77, z=-3.31, w=3.32, d=2.95, doors=[('s', 2.0, False), ('e', 1.5, True)]), dict(t='jail', x=-1.78, z=-3.31, w=3.32, d=2.95, doors=[('s', 2.0, False)])]),
    hospital=dict(w=6.87, d=9.58, side='n', rooms=[dict(t='room', x=2.05, z=1.3, w=2.77, d=2.77, doors=[('w', 2.0, False)]), dict(t='room', x=2.05, z=-1.3, w=2.77, d=2.77, doors=[('w', 2.0, False)])]),
    mart=dict(w=8.3, d=11.9, side='n', rooms=[dict(t='room', x=-2.77, z=-3.65, w=2.77, d=4.61, doors=[('e', 2.0, False), ('w', 1.5, True)])]),
    police=dict(w=9.58, d=6.87, side='e', rooms=[dict(t='jail', x=-3.13, z=-1.96, w=3.32, d=2.95, doors=[('s', 2.0, False)])]),
    fire=dict(w=9.58, d=6.87, side='n', rooms=[]), gym=dict(w=9.58, d=6.87, side='n', rooms=[]), bank=dict(w=9.58, d=6.87, side='n', rooms=[]),
    library=dict(w=9.1, d=6.51, side='n', rooms=[]), conv=dict(w=7.84, d=5.99, side='w', rooms=[]))
LMT = ['bank', 'police', 'fire', 'mart', 'hospital', 'army', 'library', 'conv', 'gym']
# 정문이 f 쪽을 보게 돌린다: 틀 좌표 (x, z) → 맵 좌표 · 틀의 벽 이름 → 맵의 벽 이름
ROT = dict(s=(lambda x, z: (x, z), dict(s='s', n='n', e='e', w='w')), n=(lambda x, z: (-x, -z), dict(s='n', n='s', e='w', w='e')),
           e=(lambda x, z: (z, -x), dict(s='e', e='n', n='w', w='s')), w=(lambda x, z: (-z, x), dict(s='w', e='s', n='e', w='n')))
def side_k(front, want):                                    # 쪽문 벽 → sideK (게임 규칙: 정문 없는 벽을 n·e·s·w 차례로 센다)
    cand = [d for d in 'nesw' if d != front]; return cand.index(want)
def landmark(t, f, cx, cz, zone):                           # 건물 하나 + 방들 (가운데 cx, cz · 정문 f)
    T = LM[t]; rot, sd = ROT[f]; w, d = (T['w'], T['d']) if f in 'ns' else (T['d'], T['w'])
    out = [dict(x=R2(cx), z=R2(cz), w=w, d=d, doors=[f], kinds={}, local=0, block=-1, t=t, zone=zone, sideK=side_k(f, sd[T['side']]))]
    for q in T['rooms']:
        ox, oz = rot(q['x'], q['z']); rw, rd = (q['w'], q['d']) if f in 'ns' else (q['d'], q['w'])
        ds = [dict(s=sd[s], w=dw, ext=ext) for s, dw, ext in q['doors']]
        # 벽에 딱 붙인다 (틀 좌표를 돌리며 생긴 반올림 틈 없이)
        x, z = cx + ox, cz + oz; bx0, bz0, bx1, bz1 = cx - w / 2, cz - d / 2, cx + w / 2, cz + d / 2
        if abs(x - rw / 2 - bx0) < 0.06: x = bx0 + rw / 2
        if abs(x + rw / 2 - bx1) < 0.06: x = bx1 - rw / 2
        if abs(z - rd / 2 - bz0) < 0.06: z = bz0 + rd / 2
        if abs(z + rd / 2 - bz1) < 0.06: z = bz1 - rd / 2
        out.append(dict(x=R2(x), z=R2(z), w=rw, d=rd, doors=[q2['s'] for q2 in ds], locks=[], kinds={}, local=0, block=-1, t=q['t'], zone=zone, parent=0, room=dict(doors=ds)))
    return out
SLOT_W, SLOT_D = 9.7, 12.0                                  # 자리: 정문 벽을 따라 9.7칸 · 깊이 12칸 (마트가 들어간다)
def slot_rect(f, fx, fz):                                   # 정문 벽 한가운데 (fx, fz) · 정문 방향 f → 자리 네모
    if f == 's': return [fx - SLOT_W / 2, fz - SLOT_D, fx + SLOT_W / 2, fz]
    if f == 'n': return [fx - SLOT_W / 2, fz, fx + SLOT_W / 2, fz + SLOT_D]
    if f == 'e': return [fx - SLOT_D, fz - SLOT_W / 2, fx, fz + SLOT_W / 2]
    return [fx, fz - SLOT_W / 2, fx + SLOT_D, fz + SLOT_W / 2]
def slot_bld(t, f, fx, fz, zone):                           # 그 자리에 t를 세운다 — 정문 벽은 늘 같은 줄, 뒤쪽이 남는다
    T = LM[t]; dep = T['d']
    cx, cz = dict(s=(fx, fz - dep / 2), n=(fx, fz + dep / 2), e=(fx - dep / 2, fz), w=(fx + dep / 2, fz))[f]
    return landmark(t, f, cx, cz, zone)

# ── 구역 배치 (구역 안 좌표: 왼쪽 위가 0, 0) ──
B, AREAS, LOTS, SLOTS, GAS, PARKS, COURTS, SITES = [], [], [], [], [], [], [], []
def bld(zi, t, x0, z0, w, d, door, **kw):
    b = dict(x=R2(ZX[zi] + x0 + w / 2), z=R2(z0 + d / 2), w=w, d=d, doors=[door], kinds={}, local=len(B), block=-1, t=t, zone=zi); b.update(kw)
    if 'garage' not in kw and 'sideK' not in kw: b['sideK'] = 0
    B.append(b); return b
def lot(zi, x0, z0, x1, z1): LOTS.append([R2(ZX[zi] + x0), z0, R2(ZX[zi] + x1), z1])
def slot(zi, f, fx, fz): SLOTS.append(dict(zone=zi, f=f, fx=R2(ZX[zi] + fx), fz=fz, r=[R2(v) for v in slot_rect(f, ZX[zi] + fx, fz)]))
def gas(zi, kind, x0, z0):                                  # 주유소 — A: 지붕이 위(큰길 남쪽 모퉁이) · B: 지붕이 아래(큰길 북쪽 모퉁이). 큰 맵의 두 주유소와 같은 꼴
    X = ZX[zi] + x0
    if kind == 'A': G = dict(r=[0, 0, 10.5, 10.5], off=[0.3, 6.4, 5.3, 10.4], can=[2.2, 0.8, 9.9, 6.0], isl=[4.2, 7.9], iz=3.4, sign=[9.8, 9.8], yardp=[('tires', 8.65, 9.8), ('bin', 8.6, 7.15), ('drum', 9.05, 8.35), ('cone', 1.2, 1.3), ('cone', 1.2, 2.7)], sp=2.2)
    else: G = dict(r=[0, 0, 9.7, 9.7], off=[0.3, 0.2, 5.3, 4.2], can=[1.7, 4.55, 9.1, 9.4], isl=[3.7, 7.3], iz=6.98, sign=[9.1, 0.7], yardp=[('tires', 9.0, 1.8), ('drum', 9.25, 2.92), ('bin', 0.65, 4.9), ('cone', 0.75, 6.4), ('cone', 0.75, 7.8)], sp=-2.2)
    sh = lambda q: [R2(q[0] + X), R2(q[1] + z0), R2(q[2] + X), R2(q[3] + z0)]
    G = dict(zone=zi, r=sh(G['r']), off=sh(G['off']), can=sh(G['can']), isl=[R2(v + X) for v in G['isl']], iz=R2(G['iz'] + z0), sign=[R2(G['sign'][0] + X), R2(G['sign'][1] + z0)], yardp=[(t, R2(px + X), R2(pz + z0)) for t, px, pz in G['yardp']], sp=G['sp'])
    o = G['off']; b = dict(x=R2((o[0] + o[2]) / 2), z=R2((o[1] + o[3]) / 2), w=R2(o[2] - o[0]), d=R2(o[3] - o[1]), kinds={}, local=len(B), block=-1, t='house', sideK=1 if kind == 'A' else 0, doors=['e'], zone=zi, gas=1); B.append(b)
    GAS.append(G); AREAS.append(dict(k='gas', r=G['r'], zone=zi, can=G['can'], isl=G['isl'], iz=G['iz']))
def park(zi, x0, z0, w, d, v, gate): P = dict(k='park', r=[R2(ZX[zi] + x0), z0, R2(ZX[zi] + x0 + w), R2(z0 + d)], zone=zi, v=v, gate=gate); PARKS.append(P); AREAS.append(P)
def court(zi, x0, z0): C = dict(k='court', r=[R2(ZX[zi] + x0), z0, R2(ZX[zi] + x0 + 10.0), R2(z0 + 9.4)], zone=zi); COURTS.append(C); AREAS.append(C)
def site(zi, x0, z0, w, d): S = dict(k='site', r=[R2(ZX[zi] + x0), z0, R2(ZX[zi] + x0 + w), R2(z0 + d)], zone=zi); SITES.append(S); AREAS.append(S)
exec(open(os.path.join(HERE, 'map_b4_layout.py')).read())

# ── 검사 ──
G_B, EDGE, DOORD, DW = 2.1, 0.8, 2.4, 1.9
def gap(a, q): return max(q[0] - a[2], a[0] - q[2], q[1] - a[3], a[1] - q[3])
def door_box(b, s=None):
    x0, z0, x1, z1 = rect(b); s = s or b['doors'][0]; cx, cz = b['x'], b['z']
    return dict(n=[cx - DW, z0 - DOORD, cx + DW, z0], s=[cx - DW, z1, cx + DW, z1 + DOORD], w=[x0 - DOORD, cz - DW, x0, cz + DW], e=[x1, cz - DW, x1 + DOORD, cz + DW])[s]
def front(b):
    if b['t'] == 'house': return None
    x0, z0, x1, z1 = rect(b); s = b['doors'][0]; D = 1.5 if b['t'] == 'store' else 1.8
    return dict(n=[x0, z0 - D, x1, z0], s=[x0, z1, x1, z1 + D], w=[x0 - D, z0, x0, z1], e=[x1, z0, x1 + D, z1])[s]
def inner(zi): x0, z0, x1, z1 = ZONES[zi]; return [x0 + RW, z0 + RW, x1 - RW, z1 - RW]
def check(top, areas, lots, tag=''):
    bad = []
    for b in top:
        r = rect(b); zr = inner(b['zone']); isg = b.get('gas')
        if r[0] < zr[0] + EDGE - 1e-6 or r[2] > zr[2] - EDGE + 1e-6 or r[1] < zr[1] + EDGE - 1e-6 or r[3] > zr[3] - EDGE + 1e-6: bad.append((tag, 'edge', b['t'], r))
        for q in ROADS:
            if gap(r, q) < EDGE - 1e-6: bad.append((tag, 'road', b['t'], R2(gap(r, q))))
        d = door_box(b); f = front(b)
        for A in areas:
            if isg and A['k'] == 'gas' and gap(r, A['r']) < 0: continue
            g = gap(r, A['r']); need = G_B if A['k'] == 'gas' else 0.4
            if g < need - 1e-6: bad.append((tag, 'area', b['t'], A['k'], R2(g)))
            if gap(d, A['r']) < 0.05 - 1e-6: bad.append((tag, 'door-area', b['t'], A['k'], R2(gap(d, A['r']))))
            if f and gap(f, A['r']) < 0.05 - 1e-6: bad.append((tag, 'front-area', b['t'], A['k']))
        if f:
            for q in ROADS:
                if gap(f, q) < 0.05 - 1e-6: bad.append((tag, 'front-road', b['t'], R2(gap(f, q))))
        for o in top:
            if o is b: continue
            q = rect(o)
            if not (isg and o.get('gas')) and gap(r, q) < G_B - 1e-6 and id(o) > id(b): bad.append((tag, 'bld', b['t'], o['t'], R2(gap(r, q))))
            if gap(d, q) < 0.05 - 1e-6: bad.append((tag, 'door-bld', b['t'], o['t']))
            if f and gap(f, q) < 0.05 - 1e-6: bad.append((tag, 'front-bld', b['t'], o['t']))
        for l in lots:
            if gap(r, l) < 0.6 - 1e-6: bad.append((tag, 'lot', b['t'], R2(gap(r, l))))
            if gap(d, l) < 0.05 - 1e-6: bad.append((tag, 'door-lot', b['t'], [R2(v) for v in l]))
    return bad
def check_static():
    bad = check([b for b in B if 'parent' not in b], AREAS, LOTS)
    for i, A in enumerate(AREAS):
        zr = inner(A['zone'])
        if A['r'][0] < zr[0] + 0.4 or A['r'][2] > zr[2] - 0.4 or A['r'][1] < zr[1] + 0.4 or A['r'][3] > zr[3] - 0.4: bad.append(('area-edge', A['k'], A['r']))
        for q in AREAS[i + 1:]:
            if gap(A['r'], q['r']) < 0.6: bad.append(('area-area', A['k'], q['k']))
    for l in LOTS:
        zi = next(i for i, z in enumerate(ZONES) if z[0] <= l[0] <= z[2]); zr = inner(zi)
        if l[0] < zr[0] + 0.4 or l[2] > zr[2] - 0.4 or l[1] < zr[1] + 0.4 or l[3] > zr[3] - 0.4: bad.append(('lot-edge', l))
        for A in AREAS:
            if gap(l, A['r']) < 0.3: bad.append(('lot-area', l, A['k']))
        for q in LOTS:
            if q is not l and gap(l, q) < 0.6: bad.append(('lot-lot', l, q))
    return bad
BAD = check_static(); SB = set(repr(q[1:]) for q in BAD)
VAR = []                                                    # 자리마다 종류별 건물 (방 포함)
for si, S in enumerate(SLOTS):
    vs = {}
    for t in LMT:
        bs = slot_bld(t, S['f'], S['fx'], S['fz'], S['zone']); vs[t] = bs
        sr = S['r']; br = rect(bs[0])
        if br[0] < sr[0] - 0.02 or br[2] > sr[2] + 0.02 or br[1] < sr[1] - 0.02 or br[3] > sr[3] + 0.02: BAD.append(('slot-size', si, t, br, sr))
        for q in check([b for b in B if 'parent' not in b] + [bs[0]], AREAS, LOTS, 'slot%d:%s' % (si, t)):
            if repr(q[1:]) not in SB: BAD.append(q)
        for rm in bs[1:]:
            rr = rect(rm)
            if rr[0] < br[0] - 0.02 or rr[2] > br[2] + 0.02 or rr[1] < br[1] - 0.02 or rr[3] > br[3] + 0.02: BAD.append(('room-out', si, t, rr, br))
    VAR.append(vs)
    for q in SLOTS[si + 1:]:
        if q['zone'] == S['zone'] and gap(S['r'], q['r']) < G_B + 2.4: BAD.append(('slot-slot', si, R2(gap(S['r'], q['r']))))

# ── 꾸미기 (map_deco.py와 같은 규칙) ──
rnd = random.Random(667)
def on_road(x, z, m=0): return any(x > q[0] - m and x < q[2] + m and z > q[1] - m and z < q[3] + m for q in ROADS)
def in_rects(x, z, RR, m=0): return any(x > q[0] - m and x < q[2] + m and z > q[1] - m and z < q[3] + m for q in RR)
def side_door(b):
    if b.get('locks') is not None or b.get('sideK') is None: return None
    cand = [d for d in 'nesw' if d not in b['doors']]; return cand[b['sideK'] % len(cand)] if cand else None
def doors_of(bs):                                           # 문 앞 (정문 · 쪽문 · 차고의 뚫린 벽 · 방의 바깥 쪽문)
    D = []
    for b in bs:
        if b['t'] in ('room', 'jail'):
            for q in b['room']['doors']:
                if q['ext']: x0, z0, x1, z1 = rect(b); cx, cz = b['x'], b['z']; D.append(dict(n=[cx - 1.1, z0 - 1.6, cx + 1.1, z0], s=[cx - 1.1, z1, cx + 1.1, z1 + 1.6], w=[x0 - 1.6, cz - 1.1, x0, cz + 1.1], e=[x1, cz - 1.1, x1 + 1.6, cz + 1.1])[q['s']])
            continue
        for d in b['doors']: D.append(door_box(b, d))
        sd = side_door(b)
        if sd: D.append(door_box(b, sd))
        for d in b.get('open', []):
            q = door_box(b, d); r = rect(b); D.append([r[0], q[1], r[2], q[3]] if d in 'ns' else [q[0], r[1], q[2], r[3]])
    return D
STATIC = [b for b in B]
CUR = dict(b=[rect(b) for b in STATIC if 'parent' not in b], doors=doors_of(STATIC), keep=[], props=[], out=None)
def zone_at(x, z): return next((i for i, q in enumerate(ZONES) if q[0] <= x <= q[2] and q[1] <= z <= q[3]), -1)
def ok(t, x, z, road=0.3, wall=0.3, lot=True, door=True, gap=0.25, area=None, am=0.3):
    r = PR[t]; zi = zone_at(x, z)
    if zi < 0: return False
    q = ZONES[zi]
    if x - r < q[0] + 0.05 or x + r > q[2] - 0.05 or z - r < q[1] + 0.05 or z + r > q[3] - 0.05: return False
    if on_road(x, z, r + road) or in_rects(x, z, CUR['b'], r + wall - 0.01): return False
    if door and in_rects(x, z, CUR['doors'], r): return False
    if lot and in_rects(x, z, LOTS, r + 0.2): return False
    if t != 'tlight' and in_rects(x, z, CUR['keep'], r): return False   # 신호등은 길모퉁이 인도라 자리와 안 겹친다
    for A in AREAS:
        if A is not area and A['k'] != 'park' and in_rects(x, z, [A['r']], r + am): return False
    return all(math.hypot(x - p[1], z - p[2]) >= r + PR[p[0]] + gap for L in CUR['props'] for p in L)
def put(t, x, z, **k):
    if not ok(t, x, z, **k): return False
    CUR['out'].append([t, R2(x), R2(z)]); return True
def force(t, x, z, inv=0): CUR['out'].append([t, R2(x), R2(z)] + ([1] if inv else []))
MISS = []
THIN = dict(lamp=0.3, tlight=0.34, pillar=0.3, flag=0.3); HK = 1.5
def hid(front_, back):
    a, c = WH[front_[0]], WH[back[0]]; dz = front_[2] - back[2]
    if front_[0] in THIN: a = (THIN[front_[0]], a[1])
    if dz <= 0.05: return 0
    cover = HK * a[1] - dz; ox = min(front_[1] + a[0] / 2, back[1] + c[0] / 2) - max(front_[1] - a[0] / 2, back[1] - c[0] / 2)
    if cover <= 0 or ox <= 0: return 0
    return (ox / c[0]) * min(1, cover / (HK * c[1]))
def hides(t, x, z, lim=0.3):
    p = [t, x, z]; return any(hid(q, p) > lim or hid(p, q) > lim for L in CUR['props'] for q in L)
def wall_pt(b, side, t, r, off=0.3):
    x0, z0, x1, z1 = rect(b)
    if side == 'n': return x1 - (x1 - x0) * t, z0 - off - r
    if side == 's': return x0 + (x1 - x0) * t, z1 + off + r
    if side == 'w': return x0 - off - r, z0 + (z1 - z0) * t
    return x1 + off + r, z1 - (z1 - z0) * t
REL = {'n': dict(F='n', B='s', L='e', R='w'), 's': dict(F='s', B='n', L='w', R='e'), 'w': dict(F='w', B='e', L='n', R='s'), 'e': dict(F='e', B='w', L='s', R='n')}
def pack(b, rel, frm, types, start=0.5, gap=0.3):
    s = REL[b['doors'][0]][rel]; x0, z0, x1, z1 = rect(b); L = (x1 - x0) if s in 'ns' else (z1 - z0)
    if s in 'ew':
        north_first = (s == 'w') != (frm == 'r'); types = sorted(types, key=lambda t: -WH[t][1] if north_first else WH[t][1])
    tot = sum(2 * PR[t] for t in types) + gap * (len(types) - 1); pos = (L - tot) / 2 if frm == 'c' else start; prev = None
    for typ in types:
        r = PR[typ]; pos += r if prev is None else prev + gap + r; done = False
        for sl in (0, .35, .7, 1.05, 1.4):
            u = pos + sl
            if u > L - 0.3: break
            t = (u / L) if frm != 'r' else 1 - u / L
            x, z = wall_pt(b, s, t, r)
            if put(typ, x, z, gap=gap if gap < 0.2 else 0.25): done = True; pos = u; break
        if not done: MISS.append((b['t'], b['zone'], rel, frm, typ)); pos -= (r if prev is None else prev + gap + r); continue
        prev = r
def by_door(b, typ, sd):
    s = b['doors'][0]; x0, z0, x1, z1 = rect(b); L = (x1 - x0) if s in 'ns' else (z1 - z0)
    for d in (DW + PR[typ] + 0.08, DW + PR[typ] + 0.45):
        t = 0.5 + sd * d / L
        if 0.05 < t < 0.95 and put(typ, *wall_pt(b, s, t, PR[typ])): return True
    MISS.append((b['t'], b['zone'], 'door', sd, typ)); return False
PROPS, SPOTS, FUEL = [], [], []
CUR['out'] = PROPS; CUR['props'] = [PROPS]
for S in SLOTS:                                             # 고정 사물은 랜드마크 자리(+ 정문 앞)를 비워 둔다 — 어느 종류가 서도 안 걸리게
    x0, z0, x1, z1 = S['r']; m_ = 1.3; f = S['f']; fr = 2.7
    CUR['keep'].append([x0 - (fr if f == 'w' else m_), z0 - (fr if f == 'n' else m_), x1 + (fr if f == 'e' else m_), z1 + (fr if f == 's' else m_)])
# 1. 주유소
for G in GAS:
    A = next(a for a in AREAS if a['k'] == 'gas' and a['zone'] == G['zone']); c = G['can']
    for px, pz in ((c[0] + .35, c[1] + .7), (c[2] - .35, c[1] + .7), (c[0] + .35, c[3] - .7), (c[2] - .35, c[3] - .7)): force('pillar', px, pz)
    for ix in G['isl']: force('pump', ix, G['iz'] - 0.85); force('pump', ix, G['iz'] + 0.85)
    force('gsign', *G['sign'])
    for t, px, pz in G['yardp']:
        if not put(t, px, pz, area=A, wall=0.2): MISS.append(('gas', t, px, pz))
    mid = (G['isl'][0] + G['isl'][1]) / 2
    FUEL.append(dict(zone=G['zone'], slots=[[R2(mid), G['iz'], 1.5708], [R2(G['isl'][0] - 1.45), G['iz'], 1.5708], [R2(G['isl'][1] + 1.45), G['iz'], 1.5708]]))
    SPOTS.append(dict(k='gas', zone=G['zone'], at=[R2(mid), R2(G['iz'] + G['sp'])], rad=2.3, mix=[['vig', 0, 1], ['police', 0, 1], ['', 2, 3], ['guard', 2, 3]]))
# 2. 공원
for P in PARKS:
    x0, z0, x1, z1 = P['r']; cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; wk = (x1 - x0) / 21; hk = min(1, (z1 - z0) / 9.4)
    force(P['v'], cx, cz - 0.2)
    for bx, bz in ((cx - 3.6 * wk, cz - 2.9 * hk), (cx + 3.6 * wk, cz - 2.9 * hk), (cx - 3.6 * wk, cz + 3.0 * hk), (cx + 3.6 * wk, cz + 3.0 * hk)): put('bench', bx, bz, area=P)
    for lx, lz in ((cx - 6.2 * wk, z0 + 0.7), (cx + 6.2 * wk, z0 + 0.7), (cx - 6.2 * wk, z1 - 0.7), (cx + 6.2 * wk, z1 - 0.7)):
        if not put('lamp', lx, lz, area=P): put('lamp', lx + 1.6, lz + (1.6 if lz < cz else -1.6), area=P)
    sg = 1 if P['gate'] == 'e' else -1; ex = x1 if sg > 0 else x0
    put('vending', ex - sg * 1.0, z0 + 1.0, area=P); put('booth', ex - sg * 1.0, z1 - 1.0, area=P); put('bin', ex - sg * 2.3, z0 + 0.7, area=P)
    bx = cx - sg * 6.6 * wk
    put('amp', bx - sg * 0.2, cz - 1.0, area=P); put('bench', bx - sg * 2.6, z1 - 1.2, area=P); put('bin', bx - sg * 3.2, z0 + 0.7, area=P)
    SPOTS.append(dict(k='busker', zone=P['zone'], at=[R2(bx - sg * 0.9), R2(cz - 0.2)], tool='guitar', mix=[['', 1, 1]]))
    SPOTS.append(dict(k='crowd', zone=P['zone'], ring=[R2(bx - sg * 0.9), R2(cz - 0.2), 2.2, 3.7, sg], mix=[['', 3, 4], ['guard', 2, 3]]))
# 3. 농구장
for C in COURTS:
    x0, z0, x1, z1 = C['r']; cx = (x0 + x1) / 2
    force('hoop', cx, z0 + 0.55); put('bench', x1 - 0.9, z1 - 2.2, area=C); put('bin', x0 + 0.7, z1 - 0.7, area=C)
    SPOTS.append(dict(k='court', zone=C['zone'], at=[R2(cx), R2(z0 + 3.6)], rad=1.9, mix=[['guard', 2, 3], ['', 2, 3], ['attacker', 2, 3]]))
# 4. 공사 현장
for S_ in SITES:
    x0, z0, x1, z1 = S_['r']; cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; dz = min(2.0, (z1 - z0) * 0.3)
    force('excavator', x0 + 2.2, z0 + dz, 1); force('pile', x1 - 1.9, z0 + dz - 0.2, 1); force('mixer', x0 + 1.4, z1 - 1.3, 1); force('toilet', x1 - 1.0, z1 - 1.3, 1)
    force('csign', cx, z1 - 0.6, 1); force('cone', cx - 1.4, z1 - 0.5, 1); force('cone', cx + 1.4, z1 - 0.5, 1); force('cone', cx + 2.4, z1 - 0.5, 1)
    SPOTS.append(dict(k='site', zone=S_['zone'], at=[R2(cx + 0.4), R2(cz + 0.6)], rad=1.9, tool='work', mix=[['', 2, 3], ['guard', 2, 3]]))
# 5. 건물마다 어울리는 사물
SETS = dict(
    mart=[('F', 'l', ['cart', 'cart', 'cart'], 0.3, 0.12), ('F', 'r', ['bench', 'vending'], 0.4, 0.2), ('B', 'l', ['dumpster', 'crate']), ('B', 'r', ['box', 'box'])],
    bank=[('F', 'l', ['bench']), ('F', 'r', ['atm', 'atm'])],
    police=[('F', 'l', ['flag', 'board']), ('F', 'r', ['cone', 'barrier', 'barrier'])],
    fire=[('F', 'l', ['hydrant', 'hose', 'exting']), ('F', 'r', ['cone', 'cone']), ('R', 'c', ['hydrant'])],
    hospital=[('F', 'l', ['wheelchair', 'wheelchair']), ('F', 'r', ['vending']), ('L', 'c', ['gurney', 'bench'])],
    army=[('F', 'l', ['flag', 'sbag']), ('F', 'r', ['ammo', 'drum'], 0.4, 0.2), ('L', 'l', ['sbag', 'crate']), ('L', 'r', ['drum']), ('R', 'c', ['drum'])],
    gym=[('F', 'l', ['bike', 'bike', 'bike']), ('F', 'r', ['bench', 'vending'])],
    library=[('F', 'l', ['bench', 'bookdrop']), ('L', 'c', ['bike', 'bike'])],
    conv=[('F', 'l', ['parasol']), ('F', 'r', ['freezer']), ('R', 'l', ['parasol', 'claw', 'bin']), ('B', 'c', ['crate'])],
    store=[('F', 'l', ['crate'], 0.35), ('F', 'r', ['drum'], 0.35), ('L', 'l', ['box'])],
)
def dress(b):
    if b['t'] in SETS:
        for rel, frm, types, *o in SETS[b['t']]: pack(b, rel, frm, types, *o)
    if b['t'] in ('bank', 'library'): by_door(b, 'planter', 1); by_door(b, 'planter', -1)
ks = 0
for b in B:
    if 'parent' in b: continue
    dress(b)
    if b['t'] == 'store':
        ks += 1
        if ks % 2: pack(b, 'B', 'c', ['dumpster'])
    if b['t'] == 'house' and not b.get('gas'):
        if not b.get('garage') and rnd.random() < 0.7: by_door(b, 'mailbox', 1 if rnd.random() < .5 else -1)
        q = rnd.random()
        if q < 0.22: pack(b, 'F', rnd.choice('lr'), ['planter'])
        elif q < 0.36: pack(b, rnd.choice('LR'), 'c', ['bike'])
        elif q < 0.52: pack(b, rnd.choice('LRB'), rnd.choice('lr'), ['bags'])
# 6. 길: 신호등 (큰길 양 끝) · 가로등 · 버스 정류장 · 소화전 · 우체통 — 세로 큰길이 없으니 세로 순환도로 안쪽 인도에 세운다
TL = dict(road=-0.05, wall=0.05, lot=False, door=False, am=-0.3)
for zi, (x0, z0, x1, z1) in enumerate(ZONES):
    H = AVE[zi]['H']; Lx, Rx = x0 + RW, x1 - RW; T, Bm = z0 + RW, z1 - RW
    if H:
        put('tlight', Lx + 0.5, H['c'] - H['hw'] - 0.3, **TL); put('tlight', Rx - 0.5, H['c'] + H['hw'] + 0.3, **TL)
        for i, u in enumerate((x0 + 11.5, x1 - 11.5)):
            for s2 in ((1, -1) if i == 0 else (-1, 1)):
                x, z = u, H['c'] + s2 * (H['hw'] + 0.28)
                if any(q[0] == 'tlight' and hid(['lamp', x, z], q) > 0.3 for q in PROPS): continue
                if put('lamp', x, z, **TL): break
    n = 2 if H else 1
    for side, xx, off in (('w', Lx + 0.28, -4.0), ('e', Rx - 0.28, 4.0)):
        for i in range(n):
            base = T + (Bm - T) * (i + 0.5) / n + off
            for du in (0, 1.5, -1.5, 3, -3, 4.5, -4.5):
                if H and abs(base + du - H['c']) < H['hw'] + 4.2: continue
                if any(q[0] == 'tlight' and hid(['lamp', xx, base + du], q) > 0.3 for q in PROPS): continue
                if put('lamp', xx, base + du, **TL): break
    um = (T + Bm) / 2 + (9 if H else 0)
    for du in (0, 2, -2, 4, -4, 6, -6, 8, -8, 10, -10, 12, -12, 14, -14):              # 버스 정류장: 동쪽 순환도로 안쪽 인도 (+ 쓰레기통)
        x, z = Rx - 1.0, um + du
        if hides('busstop', x, z): continue
        if put('busstop', x, z, road=0.05, wall=0.2, lot=False): put('bin', Rx - 0.6, um + du + 1.5, road=0.05, wall=0.1, lot=False); break
    else: MISS.append(('busstop', zi))
    for du in (0, 1.5, -1.5, 3, -3, 4.5, -4.5, 6, -6, 7.5, -7.5, 9):             # 소화전 · 우체통: 서쪽 순환도로 안쪽 인도
        x, z = Lx + 0.45, um - 14 + du
        if not hides('hydrant', x, z) and put('hydrant', x, z, road=0.0, wall=0.1, lot=False): break
    else: MISS.append(('hydrant', zi))
    for du in (0, 1.5, -1.5, 3, -3, 4.5, -4.5):
        x, z = Lx + 0.6, um + 12 + du
        if not hides('postbox', x, z) and put('postbox', x, z, road=0.0, wall=0.1, lot=False): break
    else: MISS.append(('postbox', zi))
MISS_S = MISS[:]
# 7. 랜드마크 자리마다 · 종류마다 사물
VPROPS = []
for si, S in enumerate(SLOTS):
    vp = {}
    for t in LMT:
        bs = VAR[si][t]; out = []
        CUR.update(b=[rect(b) for b in STATIC if 'parent' not in b] + [rect(bs[0])], doors=doors_of(STATIC) + doors_of(bs), keep=[], props=[PROPS, out], out=out)
        MISS = []; dress(bs[0]); vp[t] = out
        if MISS: MISS_S.append(('slot%d' % si, t, [q[2:] for q in MISS]))
    VPROPS.append(vp)
PRU = sorted(set(p[0] for p in PROPS) | set(p[0] for vp in VPROPS for L in vp.values() for p in L))
OUT = dict(seed=667, mm=BIG['mm'], zones=ZONES, roads=[[R2(v) for v in q] for q in ROADS], lots=LOTS, b=B, ring=RW, gap=BIG['gap'], passW=BIG['passW'], cross=dict(BIG['cross'], ends=[]), ave=AVE, net=NET,
           areas=[dict(k=a['k'], r=a['r'], zone=a['zone'], **{q: a[q] for q in ('can', 'isl', 'iz', 'v', 'gate') if q in a}) for a in AREAS], props=PROPS, spots=SPOTS, fuel=FUEL, pr={t: PR[t] for t in PRU},
           slots=[dict(zone=S['zone'], f=S['f'], r=S['r'], v={t: dict(b=VAR[si][t], p=VPROPS[si][t]) for t in LMT}) for si, S in enumerate(SLOTS)])
if __name__ == '__main__':
    print('검사:', len(BAD))
    for q in BAD: print('  ', q)
    from collections import Counter
    print('사물', len(PROPS), sorted(Counter(p[0] for p in PROPS).items(), key=lambda q: -q[1]))
    print('자리', [(q['k'], q['zone']) for q in SPOTS], '주유', len(FUEL))
    print('못 놓은 것', len(MISS_S));
    for q in MISS_S: print('  ', q)
    for si, vp in enumerate(VPROPS): print('자리', si, {t: len(L) for t, L in vp.items()})
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'map_b4.json'); json.dump(OUT, open(dst, 'w'), ensure_ascii=False, separators=(',', ':')); print('wrote', dst, os.path.getsize(dst))
