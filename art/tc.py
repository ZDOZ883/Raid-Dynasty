import sys;sys.path.insert(0,'.')
from creatures import *
reset();setup(150,150,8);bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=1
L=list(NEWC)+['goblin','warg','skeleton','dragon'];
for i,n in enumerate(L):
    for k,p in enumerate(MP):
        if i>=len(NEWC) and 0:continue
        try:clear();mstage(n);mon(n,p);render(f'/tmp/t/c{i}_{k}.png')
        except Exception as e:print('ERR',n,p,repr(e))
