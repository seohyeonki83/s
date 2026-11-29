import pathlib
s = pathlib.Path('c629.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c630: 판(본편)에서 처음 깨는 보물상자는 무조건 무기 (꽝 상자여도) — 무기 5종 중 랜덤, 아직 없는 무기 먼저
rep("    if (b.dud) { dust(b.foot.x, b.foot.z, 16, 1.4); for (let i = 0; i < 8; i++)",
    """    if (CH_RUN && !chFirstChest) { chFirstChest = true; const W = CH_ITEMS.filter((k) => ITEM[k] && !ITEM[k].passive && !chFull(k)), un = W.filter((k) => !chCopies(k)), P = un.length ? un : W;   /* c630: 첫 보물상자 = 무기 */
      if (P.length) { if (b.dud) dust(b.foot.x, b.foot.z, 16, 1.4); dropPickup(P[Math.floor(Math.random() * P.length)], b.foot.x, b.foot.z, b.space); return; } }
    if (b.dud) { dust(b.foot.x, b.foot.z, 16, 1.4); for (let i = 0; i < 8; i++)""")
rep("  function breakSafe(b) {\n", "  let chFirstChest = false;   // c630: 이번 판에 보물상자를 깬 적이 있나\n  function breakSafe(b) {\n")
pathlib.Path('c630_patch.py').write_text('C630_R = ' + repr(R) + '\n')
print(len(R))
