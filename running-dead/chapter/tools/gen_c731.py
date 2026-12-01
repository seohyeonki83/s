import pathlib, re
s = pathlib.Path('c730.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):                              # 그 글이 든 줄 전체 (한 줄뿐이어야 한다)
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])
def cut(a, z):
    assert s.count(a) == 1 and s.count(z) == 1, (a[:60], s.count(a), z[:60], s.count(z))
    i = s.index(a); j = s.index(z); assert i < j; return s[i:j]


# ══ c731: 시작 서브 미션 칸 가운데 정렬 (그대로 날아간다) · 박히는 순간 왼쪽 위 서브 미션이 밝게 빛나며 등장 ══
rep("padding:10px 12px;text-align:left;text-shadow:none}", "padding:10px 12px;text-align:center;text-shadow:none}")
rep("borderRadius: '12px', padding: '10px 12px', textAlign: 'left' });", "borderRadius: '12px', padding: '10px 12px', textAlign: 'center' });   /* c731: 가운데 정렬 그대로 */")
rep("chMisEl.animate([{ transform: 'scale(1.28)', filter: 'brightness(1.8)' }, { transform: 'scale(0.94)', offset: 0.55 }, { transform: 'none', filter: 'none' }], { duration: 300, easing: 'ease-out' });",
    "chMisEl.animate([{ opacity: 0, transform: 'scale(1.35)', filter: 'brightness(3) drop-shadow(0 0 10px #fff) drop-shadow(0 0 18px #ffe9a0)' }, { opacity: 1, transform: 'scale(1.12)', filter: 'brightness(2.4) drop-shadow(0 0 8px #fff) drop-shadow(0 0 14px #ffe9a0)', offset: 0.2 }, { transform: 'scale(0.96)', filter: 'brightness(1.5) drop-shadow(0 0 4px #fff)', offset: 0.55 }, { opacity: 1, transform: 'none', filter: 'none' }], { duration: 520, easing: 'ease-out' });   /* c731: 박히는 순간 밝게 빛나며 등장 */")
rep("    goalShown = true; tutOpen = true; paused = true; stopInput();\n", "    goalShown = true; tutOpen = true; paused = true; stopInput();\n    if (CH_RUN) { stage.classList.add('misHide'); const st = document.createElement('style'); st.textContent = '#stage.misHide #chmis{opacity:0!important}'; document.head.appendChild(st); }   /* c731: 왼쪽 위 서브 미션은 박히는 순간 처음 나타난다 */\n")
rep("        stage.appendChild(c); g4.style.visibility = 'hidden'; chMisEl.style.opacity = '0';", "        stage.appendChild(c); g4.style.visibility = 'hidden';")
rep("an.onfinish = () => { c.remove(); chMisEl.style.opacity = '';", "an.onfinish = () => { c.remove(); stage.classList.remove('misHide');")
rep("      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); tutOpen = false; paused = false; last = 0; }, stations.length ?", "      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); stage.classList.remove('misHide'); tutOpen = false; paused = false; last = 0; }, stations.length ?")
pathlib.Path('c731_patch.py').write_text('C731_R = ' + repr(R) + '\n')
print(len(R))
