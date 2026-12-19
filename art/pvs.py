import sys;sys.path.insert(0,'/home/claude/art');Q_=sys.argv[1:];sys.argv=['x']
N_=len(Q_)>4 and Q_[4] in('bel','coy','vin','mec')
if N_:from named import *
else:from bare import *
from PIL import Image
CL=Q_[0].split(',');J=int(Q_[1]);KK=[int(x) for x in Q_[2].split(',')];OUT=Q_[3];sp0=Q_[4] if len(Q_)>4 else 'human';RS=int(Q_[5]) if len(Q_)>5 else 256
exr(0,10);sc=bpy.context.scene;sc.render.resolution_x=sc.render.resolution_y=RS;W=Image.new('RGB',(RS*len(KK),RS*len(CL)),'#59637a')
for y,c in enumerate(CL):
    w=WP[c][J];F=frames(c,w)
    for x,k in enumerate(KK):
        clear();astage();G['act'](c,sp0,F[k],w);shoot(f'/tmp/pv_{OUT}',f'/tmp/x_pv{OUT}.exr',z0of(F[k]));m=Image.open(f'/tmp/pv_{OUT}.png').convert('RGBA');W.paste(m,(x*RS,y*RS),m)
W.save(f'/tmp/t/{OUT}.png')
