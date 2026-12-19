import sys;sys.path.insert(0,'/home/claude/art')
sys.argv=['x']
from gear import *
import cmp
exr(0,20);O='/tmp/pv/';os.makedirs(O,exist_ok=True);i=0
W=Image.new('RGB',(200*14,200*8),(80,76,90))
for c in list(WP):
    for j,w in enumerate(WP[c]):
        k=6;P=frames(c,w)[k];o=f'{O}{c}_human_{j}_{k:02d}'
        if not os.path.exists(o+'_z.png'):clear();astage();body(c,'human',P,w);shoot(o,'/tmp/x_pv.exr',z0of(P))
        for n,t in enumerate((1,2,3,4)):
            for q in 'wm':
                g=f'/tmp/g/{q}_{c}_{j}_{t}_{k:02d}'
                if not os.path.exists(g+'_z.png'):clear();astage();weap(c,w,P,t) if q=='w' else armor(c,P,t);shoot(g,'/tmp/x_pv.exr',z0of(P))
            m=cmp.comp(c,'human',j,k,t,t,O).crop((10,20,210,220));W.paste(m,(i%14*200,(i//14*4+n)*200),m)
        i+=1
W.save('/tmp/t/pv.png')
