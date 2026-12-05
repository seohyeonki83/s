import pathlib, re
s = pathlib.Path('c1033.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b) if n == 1 else (a, b, n))
def line(anchor):
    assert s.count(anchor) == 1, (anchor[:90], s.count(anchor))
    i = s.index(anchor); a = s.rfind('\n', 0, i) + 1; b = s.find('\n', i); return s[a:b]
def subs(anchor, pairs):
    L = line(anchor); N = L
    for x, y in pairs:
        assert N.count(x) == 1, (anchor[:60], x[:80], N.count(x)); N = N.replace(x, y)
    rep(L, N)
def sub(anchor, x, y): subs(anchor, [(x, y)])

# c1034: 튜토리얼 — 목표 창([확인]) 대신, 위쪽에 안내 글이 벽을 부술 때까지 떠 있다
rep("goalShown = true; tutOpen = true; paused = true; stopInput();",
    "if (CH_TUT) { goalShown = true; mmBang = true; chTutHintShow(); return; }   /* c1034: 튜토리얼은 확인 창 없이 위쪽 안내 글 */\n    goalShown = true; tutOpen = true; paused = true; stopInput();")
rep("for (const el of stage.querySelectorAll('#pick, #win, #tut, #goal, .okBtn')) el.remove();",
    "for (const el of stage.querySelectorAll('#pick, #win, #tut, #goal, .okBtn, #tutHint')) el.remove();   /* c1034 */")
rep("  function chTutFx() {",
    """  function chTutHintShow() {                   // c1034: 튜토리얼 첫 안내 — 박스 벽 토막이 하나라도 부서질 때까지 위쪽에 떠 있다
    if (document.getElementById('tutHint')) return;
    const el = document.createElement('div'); el.id = 'tutHint'; el.innerHTML = '벽 근처에서 손가락을 떼어<br>벽을 부수세요';
    Object.assign(el.style, { position: 'absolute', left: '50%', top: '120px', transform: 'translateX(-50%)', zIndex: '20', width: 'max-content', maxWidth: '88vw', textAlign: 'center', font: '900 20px/1.4 system-ui,sans-serif', color: '#fff', textShadow: '0 0 12px rgba(180,78,230,0.8), 0 2px 4px #000', pointerEvents: 'none', wordBreak: 'keep-all', opacity: '0', transition: 'opacity 0.4s' });
    stage.appendChild(el); el.getBoundingClientRect(); el.style.opacity = '1';
  }
  function chTutHintTick() {                   // c1034
    const el = document.getElementById('tutHint'); if (!el || el.dataset.done) return;
    if (!chWallObjs.some((o) => o.dead && o.B && o.B.type === 'box')) return;
    el.dataset.done = '1'; el.style.opacity = '0'; setTimeout(() => el.remove(), 450);
  }
  function chTutFx() {""")
rep("if (CH_TUT) { chFogTick(eyes); chTutFx(); }", "if (CH_TUT) { chFogTick(eyes); chTutFx(); chTutHintTick(); }   /* c1034 */")

pathlib.Path('c1034_patch.py').write_text('C1034_R = ' + repr(R) + '\n')
print(len(R))
