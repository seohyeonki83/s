# c1674: 타입 E — 길거리 인구 20% 줄임 (색마다 같은 비율) · 그다음 길거리 노랑의 10%를 경찰로
s = open('c1673.mjs').read(); R = []
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:110]); s = s.replace(o, n); R.append((o, n))
rep("* 0.75 /* c1672: 길거리 전체 4분의 1 줄임 (색마다 같은 비율) */", "* 0.75 /* c1672: 길거리 전체 4분의 1 줄임 (색마다 같은 비율) */ * 0.8 /* c1674: 20% 더 줄임 */, cop: 0.1 /* c1674: 길거리 노랑 중 경찰로 바꿀 몫 */")
rep("chTeYellow(); /* c1672 */ }", "chTeYellow(); /* c1672 */ chTeCop(); /* c1674 */ }")
rep("(CH_TEC.crowd - 1)); let k = 0;\n", "(CH_TEC.crowd - 1)); let k = 0;\n      if (n < 0) { const L = out.filter((b) => col(b) === t).sort(() => Math.random() - 0.5).slice(0, -n); chTeGone(new Set(L)); k = -L.length; }   /* c1674: 배수가 1보다 작으면 뺀다 */\n")
rep("  function chTeYellow() {", r"""  function chTeGone(gone) {   // c1674: 길거리 사람을 맵과 다시 채우기 명부에서 함께 뺀다
    if (!gone.size) return;
    for (const b of gone) { for (const o of [b.mesh, b.hpBar, b.icon, b.gauge, b.mark, b.tracer, b.tracer2]) if (o && o.parent) o.parent.remove(o); b.kind = 'gone'; }
    for (const Z of chPop.one) for (const k of ['', 'guard', 'police']) { const P = Z[k], n = P.list.length; P.list = P.list.filter((b) => !gone.has(b)); P.want = Math.max(0, P.want - (n - P.list.length)); }
    for (const G of [...chPop.gangs, ...chPop.wg]) for (const b of G.members ? G.members.slice() : []) if (gone.has(b)) { const j = G.members.indexOf(b); G.members.splice(j, 1); if (G.types && G.types.length > G.members.length) G.types.splice(Math.min(j, G.types.length - 1), 1); }
    chPop.gangs = chPop.gangs.filter((G) => !G.members || G.members.length); chPop.wg = chPop.wg.filter((G) => !G.members || G.members.length);
    let w = 0; for (const b of bodies) if (!gone.has(b)) bodies[w++] = b; bodies.length = w;
  }
  function chTeCop() {   // c1674: 길거리 노랑의 10%를 같은 자리의 배회 경찰로
    const L = bodies.filter((b) => b.kind === 'citizen' && b !== me && b.guard && !b.attacker && !b.vig && !b.police && !b.military && !b.robot && !b.boss && !b.fixed && !b.space && !spaceOf(b.foot.x, b.foot.z)).sort(() => Math.random() - 0.5), Y = L.slice(0, Math.round(L.length * CH_TEC.cop)), ex = chExact, nm = chNoMix;
    chTeGone(new Set(Y)); chExact = true; chNoMix = true;   // 진압 로봇 섞기 없이 경찰 그대로
    for (const b of Y) chPut(b.foot.x, b.foot.z, chRoamArea(b.foot.x, b.foot.z), 'police').street = true;
    chExact = ex; chNoMix = nm; chTeCrowdN.cop = [L.length, Y.length];
  }
  function chTeYellow() {""")
# ── 타입 E 도로 — 좀비가 보이게 밝게 · 초록 바는 흰 바로 ──
rep("road: 0x50545b, lot: 0x6e737b, kerb: 0xc6cace, strip: 0x868b93, /* c1671: 대도시 — 아스팔트는 짙게 */", "road: 0x7d828a /* c1674: 좀비가 보이게 밝게 */, lot: 0x888d95, kerb: 0xd6d9dc, strip: 0x868b93,")
rep("[bus, 0x3f8a63, 0.55, -0.8965]", "[bus, 0xffffff, 0.5, -0.8965] /* c1674: 초록 → 하양 (좀비 색과 겹침) */")
rep("초록 자전거 차로 · 지하철", "흰 자전거 차로 · 지하철")
open('c1674_patch.py', 'w').write('C1674_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
