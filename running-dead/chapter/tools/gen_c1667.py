# c1667: 판 안 최고 레벨 30
s = open('c1666.mjs').read(); R = []
def rep(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:90]); s = s.replace(o, n); R.append((o, n))
rep("CH_XP_UP = 2;", "CH_XP_UP = 2, CH_LV_MAX = 30 /* c1667: 최고 레벨 */, chLvTop = () => CHAPTER && level + pendingLv >= CH_LV_MAX;")
rep("한계 도전은 레벨업 없음 */\n    xp++;", "한계 도전은 레벨업 없음 */\n    if (chLvTop()) return;   /* c1667 */\n    xp++;")
rep("pendingLv++; }\n    drawLv();", "pendingLv++; if (chLvTop()) xp = 0; }\n    drawLv();")
rep("box.querySelector('.lv').textContent = 'Lv ' + level;\n", "box.querySelector('.lv').textContent = 'Lv ' + level + (CHAPTER && level >= CH_LV_MAX ? ' MAX' : '');\n    if (chLvTop()) { box.querySelector('.bar i').style.width = '100%'; box.querySelector('.xp').textContent = 'MAX'; return; }   /* c1667 */\n")
open('c1667_patch.py', 'w').write('C1667_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
