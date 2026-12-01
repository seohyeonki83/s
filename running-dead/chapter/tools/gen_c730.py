import pathlib, re
s = pathlib.Path('c729.mjs').read_text()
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


# ══ c730: 시작 목표 [확인] → 창은 닫히고, 서브 미션 칸만 작아지며 왼쪽 위 서브 미션 자리로 날아가 박힌다 ══
rep("      el.classList.remove('on'); dim.style.transition = 'opacity 0.6s ease-in'; dim.style.opacity = '0';\n",
    "      el.classList.remove('on'); dim.style.transition = 'opacity 0.6s ease-in'; dim.style.opacity = '0';\n"
    "      let misFly = 0;   /* c730: 서브 미션 칸이 왼쪽 위로 날아가 박힌다 */\n"
    "      { const g4 = CH_RUN && el.querySelector('.g4'); if (g4 && chMisEl) {\n"
    "        const a = g4.getBoundingClientRect(), t = chMisEl.getBoundingClientRect(), c = g4.cloneNode(true);\n"
    "        Object.assign(c.style, { position: 'absolute', zIndex: '24', margin: '0', left: (a.left - sr.left) + 'px', top: (a.top - sr.top) + 'px', width: a.width + 'px', boxSizing: 'border-box', transformOrigin: '0 0', pointerEvents: 'none', font: '800 14px/1.5 system-ui,sans-serif', color: '#e8ecf2', background: 'rgba(10,14,20,0.75)', border: '1px solid rgba(255,255,255,0.15)', borderRadius: '12px', padding: '10px 12px', textAlign: 'left' });\n"
    "        stage.appendChild(c); g4.style.visibility = 'hidden'; chMisEl.style.opacity = '0';\n"
    "        const k = Math.min(t.width / a.width, t.height / a.height), dx = t.left - a.left, dy = t.top - a.top;\n"
    "        const an = c.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${dx * 0.15}px, ${dy * 0.15}px) scale(${0.9})`, opacity: 1, offset: 0.25 }, { transform: `translate(${dx}px, ${dy}px) scale(${k})`, opacity: 0.35 }], { duration: 560, easing: 'cubic-bezier(.5,0,.75,1)', fill: 'forwards' });\n"
    "        misFly = 560;\n"
    "        an.onfinish = () => { c.remove(); chMisEl.style.opacity = ''; chMisEl.animate([{ transform: 'scale(1.28)', filter: 'brightness(1.8)' }, { transform: 'scale(0.94)', offset: 0.55 }, { transform: 'none', filter: 'none' }], { duration: 300, easing: 'ease-out' }); };\n"
    "      } }\n")
rep("      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); tutOpen = false; paused = false; last = 0; }, POP + FLY + stations.length * GAP + 120);",
    "      setTimeout(() => { el.remove(); dim.remove(); okBtn.remove(); tutOpen = false; paused = false; last = 0; }, stations.length ? POP + FLY + stations.length * GAP + 120 : misFly + 320);   /* c730: 경찰서 느낌표가 없으면 서브 미션이 박히고 바로 시작 */")
pathlib.Path('c730_patch.py').write_text('C730_R = ' + repr(R) + '\n')
print(len(R))
