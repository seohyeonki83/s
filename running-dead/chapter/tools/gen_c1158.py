import pathlib, importlib.util
spec = importlib.util.spec_from_file_location('p', 'c1157_patch.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s = pathlib.Path('c1157.mjs').read_text()
R = []
for old, new in reversed(m.C1157_R):
    assert s.count(new) == 1, new[:60]; R.append((new, old))
pathlib.Path('c1158_patch.py').write_text('C1158_R = ' + repr(R) + '\n'); print('GEN_OK', len(R))
