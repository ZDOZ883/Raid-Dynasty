import sys;sys.path.insert(0,'.')
from scenes import *
reset()
if sys.argv[1]=='t':
    setup(1300,1300,64,False);cam((-.9,-12.5,5.2),(-.8,0,1.9),lens=47);title(B());render('/tmp/r/s_title.png')
else:
    setup(288,288,28)
    for c in CLS:
        for s in SPS:clear();stage();b=hero(c,s,'hit');b.root.location.x-=.34;render(f'/tmp/r/h_{c}_{s}_hit.png')
