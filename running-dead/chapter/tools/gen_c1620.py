import pathlib
s = pathlib.Path('c1619.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
# D 시야 = 튜토리얼 그대로 (본 곳은 회색 · 안 본 곳은 검정) — c1618의 '시야 밖 완전 검정' 되돌림
rep("fog.material.opacity = CH_TL ? 1 : FOG; fog.material.color.setHex(CH_TL ? 0 : 0x0b0b0d);   /* c1618: 타입 D — 시야 밖도 회색 대신 완전 검정 */ ", "")
pathlib.Path('c1620_patch.py').write_text('C1620_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
