import pathlib
s = pathlib.Path('c1464.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new) if n == 1 else (old, new, n))
rep("""<span class="k2">보유 캐릭터 ${L.length + 1}</span><span class="k2">눌러서 사용하기</span></div><div class="chl">`;
      h += [null, ...L].map((c) => { const id = c ? c.id : 0;""",
"""<span class="k2">보유 캐릭터 ${L.length}</span><span class="k2">누르면 선택 · 한 번 더 누르면 해제</span></div><div class="chl">`;   /* c1465: 기본 좀비 칸 없음 — 아무것도 안 고르면 기본 좀비 */
      h += (L.length ? '' : '<div class="k2" style="grid-column:1/-1;text-align:center;padding:18px 0">보유 캐릭터가 없습니다</div>') + L.map((c) => { const id = c.id;""")
rep("""${!sel ? 'disabled data-why="장비가 없는 기본 좀비는 융합할 수 없습니다"' : !canF ? 'disabled data-why="장비가 겹치지 않는 캐릭터가 있어야 합니다"' : ''}>융합</button><button class="mbt r dz" data-cdis="1" ${sel ? '' : 'disabled data-why="기본 좀비는 분해할 수 없습니다"'}>분해</button>""",
"""${!sel ? 'disabled data-why="융합할 캐릭터를 먼저 선택하세요"' : L.length < 2 ? 'disabled data-why="캐릭터가 2마리 이상 있어야 융합할 수 있습니다"' : !canF ? 'disabled data-why="장비가 겹치지 않는 캐릭터가 있어야 합니다"' : ''}>융합</button><button class="mbt r dz" data-cdis="1" ${sel ? '' : 'disabled data-why="분해할 캐릭터를 먼저 선택하세요"'}>분해</button>""")
rep("""CH_SV.chU = +b.dataset.cid || 0; chSave();""", """const ci = +b.dataset.cid || 0; CH_SV.chU = ci === CH_SV.chU ? 0 : ci; chSave();""")
pathlib.Path('c1465_patch.py').write_text('C1465_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
