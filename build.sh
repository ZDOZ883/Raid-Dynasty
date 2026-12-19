#!/bin/sh
# Puts src/ together into index.html, and src/saga.js into engine.js
cd "$(dirname "$0")"
python3 - <<'E'
s=open('engine.js').read();i=s.index('/*SAGA<*/')+9;j=s.index('/*>SAGA*/')
open('engine.js','w').write(s[:i]+'\n'+open('src/saga.js').read()+s[j:])
E
(cat src/head.html; echo '{'; cat src/snd.js src/qol.js src/sagaui.js src/ui.js; echo '}</script></body></html>') > index.html
