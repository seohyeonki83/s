# c1717: 육상선수 — 덮치기 거리 ×1.5 → 이동 속도 5% · 건잭 HP −15% · 공격력 +15%
import io
S = io.open('c1716.mjs', encoding='utf-8').read(); R = []
def rep(o, n):
    global S
    assert S.count(o) == 1, (S.count(o), o[:110]); S = S.replace(o, n); R.append((o, n))
rep("shoes: '덮치기 거리 ×1.5 · 근접 공격 10% 회피'", "shoes: '이동 속도 +5% · 근접 공격 10% 회피'")
rep("shoes: '덮치기 거리가 1.5배로 늘어납니다.<br>", "shoes: '이동 속도가 5% 빨라집니다.<br>")
rep("const meSpeed = () => MY_SPEED * (", "const chShoeK = () => CHAPTER && chChr.has('shoes') ? 1.05 : 1;   /* c1717: 육상선수 — 나만 */\n  const meSpeed = () => MY_SPEED * chShoeK() * (")
rep("if (chChr.has('shoes')) me.attack = ATTACK * 1.5;   // 육상선수 — 덮치는 거리", "me.speed *= chShoeK();   // c1717: 육상선수 — 이동 속도 5%")
rep("* 3200 / 5000 /* c1651: 건잭 HP 3200 (첫 맵) */", "* 3200 * 0.85 / 5000 /* c1717: 건잭 HP 15% 낮춤 (2720) · c1651: 3200 (첫 맵) */")
rep("c.dmgK = 1.5 / 0.759 / 3 * 0.9 /* c1638: 건잭 데미지 10% 낮춤 */", "c.dmgK = 1.5 / 0.759 / 3 * 0.9 /* c1638: 건잭 데미지 10% 낮춤 */ * 1.15 /* c1717: 15% 올림 */")
io.open('c1717_patch.py', 'w', encoding='utf-8').write('C1717_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
