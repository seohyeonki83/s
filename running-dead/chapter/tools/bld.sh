#!/bin/bash
# usage: ./bld.sh N  → gen, build, variants (m, t, _e)
set -e
N=$1; P=$((N-1))
python3 gen_c$N.py
[ -f build_c$N.py ] || sed "s/^R += C${P}_R\$/R += C${P}_R\nfrom c${N}_patch import C${N}_R\nR += C${N}_R/" build_c$P.py > build_c$N.py
python3 build_c$N.py c$N | tail -1
node --check c.mjs && cp c.mjs c$N.mjs && python3 mkvar.py c$N >/dev/null
for v in m t; do sed "s/window.__map = \"b\";/window.__map = \"$v\";/" var/c$N.html > var/c$N$v.html; done
sed "s/window.__map = \"b\";/window.__map = \"m\"; window.__stg = 1; window.__dif = \"e\";/; s/window.__rd = { get me() { return me; },/window.__rd = { ev: (s) => eval(s), get me() { return me; },/" var/c$N.html > var/c${N}_e.html
echo BUILD_OK
