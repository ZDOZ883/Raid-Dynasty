import sys,time;sys.path.insert(0,'/home/claude/art')
from heroes import *
reset();setup(256,256,24)
t=time.time()
for i,(c,s) in enumerate(zip(CLS,(SPS*2)[:10])):
    clear();stage();hero(c,s,POSES[i%3]);render(f'/tmp/t/{i}.png')
print('T',time.time()-t)
