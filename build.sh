cd /home/claude/game; python3 - <<'E'
import re
s=open('engine.js').read();i=s.index('/*SAGA<*/')+9;j=s.index('/*>SAGA*/');open('engine.js','w').write(s[:i]+'\n'+open('saga.js').read()+s[j:])
E
(cat head.html; echo '{'; cat snd.js qol.js sagaui.js banter.js ui.js; echo '}</script></body></html>') > index.html; wc -c index.html engine.js
