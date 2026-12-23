# c1727: 보스 사진을 지금 그림으로 다시 찍어 넣음 (건트럭 · 불도저 · 장갑차 · 탱크 · 군사기지 · 군수공장) — boss_*_c1727.jpg
import io, re, base64
S = io.open('c1726.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
def img(k): return 'data:image/jpeg;base64,' + base64.b64encode(open('boss_%s_c1727.jpg' % k, 'rb').read()).decode()
def one(pat, k):
    m = re.findall(pat, S); assert len(m) == 1, (len(m), pat); rep(m[0], img(k))
J = r'data:image/jpeg;base64,[A-Za-z0-9+/=]+'
one(r'CH_TB_IMG = \{"e": "(' + J + ')"', 'base_e')
one(r'CH_TB_IMG = [^\n]*"h": "(' + J + ')"', 'base_h')
one(r'CH_BOSS_IMG = [^\n]*"dozer": "(' + J + ')"', 'dozer')
one(r'CH_BOSS_IMG = [^\n]*"tank": "(' + J + ')"', 'apc')
one(r'CH_BOSS_IMG\.btank = "(' + J + ')"', 'tank')
one(r'CH_BOSS_IMG\.gtruck = "(' + J + ')"', 'gtruck')
m = re.findall(r"  const CH_TC_IMG = 'data:image/svg\+xml,'[^\n]*\n", S); assert len(m) == 1, len(m)
print(m[0][-160:]); rep(m[0], "  const CH_TC_IMG = '" + img('factory') + "';   /* c1727: 임시 그림 → 실제 사진 */\n")
io.open('c1727_patch.py', 'w', encoding='utf-8').write('C1727_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
