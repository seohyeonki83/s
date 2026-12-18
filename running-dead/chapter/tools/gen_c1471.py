import pathlib
s = pathlib.Path('c1470.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("""<div class="v">거점 파괴</div><div class="bn">핵을 모두 부수고 잔당 처리</div></div></div>`;""", """<div class="v">거점 파괴</div><div class="bn">${CH_TB_LIM[d]}초 안에 거점 보스 파괴</div></div><img src="${CH_TB_IMG[d]}" alt=""></div>`;""")   # c1471: 타임어택 넣고 잔당 처리 문구 뺌
import base64, json
TBI = {d: 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path('tb_base_' + d + '.jpg').read_bytes()).decode() for d in 'enh'}
rep("  const CH_BBOT_IMG = ", "  const CH_TB_IMG = " + json.dumps(TBI) + ";   /* c1471: 타입 B 거점 사진 (게임 화면 · 핵 1 · 2 · 3개) */\n  const CH_BBOT_IMG = ")
pathlib.Path('c1471_patch.py').write_text('C1471_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
