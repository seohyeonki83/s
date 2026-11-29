import pathlib
s = pathlib.Path('c622.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
# c623: 진 판 결과 창 — 달성했던 서브 미션은 연출 없이 처음부터 빨간 X (c616의 X가 찍히는 연출 · 줄 긋기 · '취소' 글자는 뺀다)
a = "    if (CH_RUN) { const lost = !win;   /* c616:"
i = s.index(a); j = s.index("}).join(''); }", i) + len("}).join(''); }")
new = r"""    if (CH_RUN) { const lost = !win;   /* c623: 지면 — 달성했던 서브 미션은 연출 없이 바로 빨간 X */
      h += `<div style="margin-top:12px;font:900 11px system-ui;color:#8fa0b8;letter-spacing:1px">서브 미션${win ? '' : ' · 실패해서 받지 못함'}</div>` + [0, 1].map((i) => { const dn = chMis[i].done, cx = lost && dn;
        return `<div style="display:flex;align-items:center;gap:8px;margin-top:5px;font:700 13px system-ui;color:${dn && !lost ? '#fff' : '#8a93a3'}"><span style="width:20px;height:20px;border-radius:6px;border:2px solid ${cx ? '#ff5a5a' : dn ? '#5fd38f' : '#4a5668'};background:${cx ? '#4a1518' : dn ? '#2e9e5b' : 'transparent'};display:flex;align-items:center;justify-content:center;font:900 13px system-ui;flex:none;color:${cx ? '#ff6b6b' : '#fff'}">${cx ? '✕' : dn ? '✓' : ''}</span>${chMisTxt(CH_DIF, i)}</div>`; }).join(''); }"""
rep(s[i:j], new)
pathlib.Path('c623_patch.py').write_text('C623_R = ' + repr(R) + '\n')
print(len(R))
