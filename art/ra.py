import sys,os;sys.path.insert(0,'.')
from anim import *
cs=sys.argv[1].split(',');os.makedirs('/tmp/a',exist_ok=True)
reset();setup(256,256,20);bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=1
for s in SPS:
    for c in cs:
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                o=f'/tmp/a/{c}_{s}_{j}_{k:02d}.png'
                if os.path.exists(o):continue
                clear();astage();act(c,s,P,w);render(o)
print('ALLDONE')
