import sys;sys.path.insert(0,'/home/claude/art')
import numpy as np
from PIL import Image
D=sys.argv[1]
def lay(c,s,j,k,Ls,erase):
    b=np.array(Image.open(f'/tmp/d/{c}_{s}_{j}_{k:02d}.png')).astype(float);z,m=[np.array(x).astype(float) for x in Image.open(f'/tmp/d/{c}_{s}_{j}_{k:02d}_z.png').split()]
    if erase:q=m==55;b[q,3]=0;z[q]=0
    for p in Ls:
        g=np.array(Image.open(p+'.png')).astype(float);gz=np.array(Image.open(p+'_z.png').split()[0]).astype(float);v=(g[...,3]>0)&((gz>=z-2)|(b[...,3]<128));a=np.where(v,g[...,3]/255,0)[...,None];b[...,:3]=g[...,:3]*a+b[...,:3]*(1-a);b[...,3]=np.maximum(b[...,3],a[...,0]*255);z=np.where(v&(gz>0),gz,z)
    return Image.fromarray(b.astype(np.uint8))
W=Image.new('RGB',(220*8,220*5),(80,76,90))
for i,c in enumerate('knight barbarian wizard cleric'.split()):
    for n,k in enumerate((0,6)):
        for t in range(5):
            L=[f'{D}/c_{c}_0_{t}_{k:02d}',f'{D}/{"e" if t else "h"}_{c}_0_{t}_{k:02d}'];m=lay(c,'human',0,k,L,t>0 and not(c in('wizard','cleric') and t==4)).crop((0,0,220,220));W.paste(m,((i*2+n)*220,t*220),m)
W.save('/tmp/t/w.png')
