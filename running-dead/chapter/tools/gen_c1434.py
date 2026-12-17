import pathlib
s = pathlib.Path('c1433.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("if (CHAPTER && CH_TYPEB && c.sg && !c.tbFac && !c.mad && !c.sgDrop) {", "if (CHAPTER && CH_TYPEB && c.shR && c.tbLdr && !c.mad && !c.sgDrop) {")
rep("c.sgDrop = k; dropPickup(k,", "c.sgDrop = k; if (chB) chB.shDrop = k; dropPickup(k,")
rep("/* c1433: 타입 B 진압 로봇이 터지면 무기 또는 장비 하나 (반반 · 끝까지 찬 건 빼고) */", "/* c1434: 진압 로봇 → 진압대 대장 방패 로봇 (기지 방패 로봇은 chTbShDie 드롭 그대로) */ /* c1433: 타입 B 진압 로봇이 터지면 무기 또는 장비 하나 (반반 · 끝까지 찬 건 빼고) */")
import pathlib; pathlib.Path('c1434_patch.py').write_text('C1434_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
