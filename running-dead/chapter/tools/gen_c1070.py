import pathlib, re
s = pathlib.Path('c1069.mjs').read_text()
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

# c1070: 성장 판 — 강화 버튼을 누르고 있으면 쭉 연속으로 (못 올리거나 MAX면 멈춘다)
A = "      sheet.onclick = (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return; if (b.classList.contains('x')) { setMode(null); return; } onClick(b); }; };"
rep(A, A + r'''
    { let hT = 0, hI = 0, hK = null, hFired = false;   /* c1070: 꾹 누르기 — 0.35초 뒤부터 0.09초마다 같은 버튼을 누른다 (판이 다시 그려져도 같은 버튼을 찾아서) */
      const hStop = () => { clearTimeout(hT); clearInterval(hI); hT = hI = 0; hK = null; };
      ov.addEventListener('pointerdown', (e) => { const b = e.target.closest && e.target.closest('button[data-up], button[data-tr]'); hStop(); hFired = false; if (!b || b.disabled || !sheet) return;
        hK = b.dataset.up ? ['up', b.dataset.up] : ['tr', b.dataset.tr];
        hT = setTimeout(() => { hI = setInterval(() => { if (!hK) return hStop(); const q = sheet && sheet.querySelector(`button[data-${hK[0]}="${hK[1]}"]`); if (!q || q.disabled) return hStop(); hFired = true; q.click(); }, 90); }, 350); }, true);
      for (const t of ['pointerup', 'pointercancel']) window.addEventListener(t, hStop, true);
      ov.addEventListener('click', (e) => { if (hFired && e.isTrusted) { hFired = false; e.stopPropagation(); e.preventDefault(); } }, true);   // 손을 뗄 때 한 번 더 눌리지 않게
      ov.addEventListener('contextmenu', (e) => { if (e.target.closest && e.target.closest('button[data-up], button[data-tr]')) e.preventDefault(); }); }''')

# c1070: 뽑기 연출 1/3 빠르게 (시간 2/3)
rep("const an = (el, k2, o) => el.animate ? el.animate(k2, o) : null, tint = best ? G.col : '#ffffff';",
    "const GK = 2 / 3 /* c1070: 뽑기 연출 시간 2/3 */, an = (el, k2, o) => el.animate ? el.animate(k2, Object.assign({}, o, { duration: o.duration * GK, delay: (o.delay || 0) * GK })) : null, tint = best ? G.col : '#ffffff';")
rep("if (mode === 'eqs') eqSheet(got); }; }, 120 * CH_GC_N + 350); };", "if (mode === 'eqs') eqSheet(got); }; }, (120 * CH_GC_N + 350) * GK); };")

pathlib.Path('c1070_patch.py').write_text('C1070_R = ' + repr(R) + '\n')
print(len(R))
