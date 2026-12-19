import sys;sys.path.insert(0,'.')
from anim import *
import time
reset();setup(160,160,10);t=time.time();n=0
cs=sys.argv[1].split(',');sp=SPS
for i,c in enumerate(cs):
    for j,w in enumerate(WP[c]):
        for k,P in enumerate(frames(c,w)):
            if j==1 and k>10:continue
            clear();astage();act(c,sp[(i*3+int(sys.argv[2]))%10],P,w);render(f'/tmp/t/an_{i}_{j}_{k}.png');n+=1
print('PER',(time.time()-t)/n)
