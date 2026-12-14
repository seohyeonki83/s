import pathlib
s = pathlib.Path('c1331.mjs').read_text()
R = []
def rep(old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    R.append((old, new))
rep("st.textContent = '#stars,#chmis,#lvbox,#gene{display:none!important}';", "st.textContent = '#stars,#chmis,#lvbox,#gene,#minimap{display:none!important}';   /* c1332: 미니맵도 없음 */")
import pathlib; pathlib.Path('c1332_patch.py').write_text('C1332_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
