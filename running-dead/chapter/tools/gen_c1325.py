import pathlib
s = pathlib.Path('c1324.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("CH_LIM_GRP = 6, CH_LIM_GAP = 5;   // 원 반지름 · 웨이브 보상 보석 · 기다림 · 웨이브 분량 (경찰 50마리) · 6그룹 · 5초마다",
    "CH_LIM_GRP = 6, CH_LIM_GAP = 2.5;   // 원 반지름 · 웨이브 보상 보석 · 기다림 · 웨이브 분량 (경찰 50마리) · 6그룹 · 2.5초마다 (15초 안에 다 나온다)")
rep("// 웨이브 w 부르기 — 6그룹이 5초마다 나온다", "// 웨이브 w 부르기 — 6그룹이 2.5초마다 나온다")
import pathlib; pathlib.Path('c1325_patch.py').write_text('C1325_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
