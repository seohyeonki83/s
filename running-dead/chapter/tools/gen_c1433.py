import pathlib
s = pathlib.Path('c1432.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (CHAPTER && c.tbFac) chTbFacDie(c);   /* c1403 */", "if (CHAPTER && c.tbFac) chTbFacDie(c);   /* c1403 */\n    if (CHAPTER && CH_TYPEB && c.sg && !c.tbFac && !c.mad && !c.sgDrop) { const ok = (k) => ITEM[k] && !chFull(k), W = CH_WPN5.filter(ok), G = CH_ITEMS.filter((k) => !CH_WPN5.includes(k) && ok(k)), P = Math.random() < 0.5 ? (W.length ? W : G) : (G.length ? G : W); if (P.length) { const k = P[Math.floor(Math.random() * P.length)]; c.sgDrop = k; dropPickup(k, c.foot.x, c.foot.z, spaceOf(c.foot.x, c.foot.z) || c.space || null); } }   /* c1433: 타입 B 진압 로봇이 터지면 무기 또는 장비 하나 (반반 · 끝까지 찬 건 빼고) */")
import pathlib; pathlib.Path('c1433_patch.py').write_text('C1433_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
