import pathlib
s = pathlib.Path('c668.mjs').read_text()
R = []
def rep(a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); R.append((a, b))
def cut(a, z):
    i = s.index(a); j = s.index(z, i) + len(z); t = s[i:j]; assert s.count(t) == 1, a[:60]; return t
# c669: 특성 게이지 — 30칸을 다 늘어놓고 3칸씩 묶는다 (10묶음). 한 묶음(3칸)이 찰 때마다 단계 +1 연출 (숫자 팡 · '+1' 떠오름 · 그 묶음 번쩍)
rep("    const trSheet = (pop) => {", "    const trSheet = (pop, stepUp) => {   /* c669: stepUp = 방금 한 묶음(3칸)이 다 찼다 */")
rep(cut("      const dots = (n) => `<div class=\"dt\">${Array.from({ length: 10 }", "// c668: 3칸으로 나눈 게이지 — 다 차면 한 단계\n"),
"""      const g30 = (n, h) => `<div class="tg30" data-n="${n}" style="display:flex;gap:${h > 10 ? 5 : 3}px;width:100%;margin:${h > 10 ? '10px 0 4px' : '5px 0 0'}">${Array.from({ length: 10 }, (_, gi) => { const f = Math.max(0, Math.min(3, n - gi * 3)), dn = f === 3;   // c669: 30칸 = 3칸 묶음 10개 (묶음이 다 차면 테두리가 켜진다)
        return `<span class="tgg${dn ? ' dn' : ''}" style="flex:1;min-width:0;display:flex;gap:1px;padding:1px;border-radius:4px;box-sizing:border-box;${dn ? 'background:rgba(199,155,255,.25);box-shadow:0 0 0 1px #c79bff,0 0 6px rgba(199,155,255,.5)' : 'box-shadow:0 0 0 1px #343d4c'}">${[0, 1, 2].map((i) => `<i style="flex:1;min-width:0;height:${h}px;border-radius:2px;${i < f ? 'background:#c79bff' : 'background:#0d1118'}"></i>`).join('')}</span>`; }).join('')}</div>`;
""")
rep("</div></div></div>${dots(S)}` +\n" + cut("        `<div class=\"tgw\" style=", "3칸 = 한 단계</span></div>` +\n"),
    "</div></div></div>${g30(L, 14)}` +\n        `<div class=\"tgw\" style=\"display:flex;justify-content:space-between;margin:0 0 8px;font:800 12px system-ui;color:#9aa6b8\"><span>3칸이 차면 한 단계</span><b style=\"color:#c79bff\">${L} / 30칸</b></div>` +\n")
rep("<span class=\"n1\">${d.nm}</span>${dots(sl)}</span>${l >= CH_TR_MAX ? '' : gauge(l % 3, 34, 9)}<span class=\"lv\">", "<span class=\"n1\">${d.nm}</span>${g30(l, 8)}</span><span class=\"lv\">")
rep("{ const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } trSheet(k); });", "{ const m = ov.querySelector('.map'); draw(m ? m.scrollLeft : 0); } trSheet(k, (l + 1) % 3 === 0); });")
rep(cut("      const t = sheet && sheet.querySelector('.sh'); if (t) t.scrollTop = keep;\n    };\n    const tutSheet = () => {", "{"),
"""      const t = sheet && sheet.querySelector('.sh'); if (t) t.scrollTop = keep;
      if (pop && sheet) {   // c669: 강화 연출 — 방금 찬 칸이 톡 · 한 묶음이 다 찼으면 단계 숫자가 팡 하고 '+1'이 떠오른다
        const cs = sheet.querySelectorAll('.trd .tgg i'), c1 = cs[L - 1]; if (c1 && c1.animate) c1.animate([{ transform: 'scale(2.4)', filter: 'brightness(2)' }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 260, easing: 'ease-out' });
        if (stepUp) { const lv = sheet.querySelector('.trd .lv'), g = sheet.querySelectorAll('.trd .tgg')[S - 1], rl = sheet.querySelector('.trt.on .lv');
          if (g && g.animate) g.animate([{ transform: 'scale(1)', filter: 'brightness(1)' }, { transform: 'scale(1.9)', filter: 'brightness(2.4)', offset: 0.3 }, { transform: 'scale(1)', filter: 'brightness(1)' }], { duration: 650, easing: 'ease-out' });
          if (lv && lv.animate) { lv.style.transformOrigin = 'left center'; lv.animate([{ transform: 'scale(1)', color: '#c79bff' }, { transform: 'scale(2)', color: '#ffd34d', offset: 0.35 }, { transform: 'scale(1)', color: '#c79bff' }], { duration: 700, easing: 'cubic-bezier(.2,1.6,.4,1)' });
            const fl = document.createElement('span'); fl.className = 'trp1'; fl.textContent = '+1'; fl.style.cssText = 'position:absolute;margin-left:10px;font:900 24px system-ui;color:#ffd34d;text-shadow:0 0 10px rgba(255,211,77,.85);pointer-events:none;white-space:nowrap'; lv.appendChild(fl);
            if (fl.animate) fl.animate([{ transform: 'translateY(8px) scale(.4)', opacity: 0 }, { transform: 'translateY(-4px) scale(1.3)', opacity: 1, offset: 0.25 }, { transform: 'translateY(-12px) scale(1)', opacity: 1, offset: 0.7 }, { transform: 'translateY(-30px) scale(1)', opacity: 0 }], { duration: 1100, easing: 'ease-out', fill: 'forwards' }); setTimeout(() => fl.remove(), 1150); }
          if (rl && rl.animate) rl.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.7)', color: '#ffd34d', offset: 0.35 }, { transform: 'scale(1)' }], { duration: 600, easing: 'ease-out' }); }
      }
    };
    const tutSheet = () => {""")
pathlib.Path('c669_patch.py').write_text('C669_R = ' + repr(R) + '\n')
print(len(R))
