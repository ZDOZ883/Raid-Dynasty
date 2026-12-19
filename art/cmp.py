import sys
from PIL import Image
import numpy as np
TM=[None,'#9ec7a4','#78aef5','#7450a8','#ffc84a'];TC=[None,'#3f8a5c','#3068c8','#6a36a0','#f6e7c2']
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def comp(c,s,j,k,tw,ta,D='/tmp/c'):
    b=np.array(Image.open(f'{D}/{c}_{s}_{j}_{k:02d}.png')).astype(float);z,m=[np.array(x).astype(float) for x in Image.open(f'{D}/{c}_{s}_{j}_{k:02d}_z.png').split()]
    if ta:
        for v,T in((120,TC),(240,TM)):
            q=m==v
            if q.any():l=b[...,:3]@[.3,.59,.11];av=l[q].mean();r=l/av;t=hx(T[ta]);o=t*np.minimum(r,1.25)[...,None]*.85+np.maximum(r-1.5,0)[...,None]*90;f=.85 if v==240 else .75;b[q,:3]=np.clip(o*f+b[...,:3]*(1-f),0,255)[q]
    L=[('m',ta)] if ta else []
    for q,t in L+[('w',tw)]:
        p=f'/tmp/g/{q}_{c}_{j}_{t}_{k:02d}';g=np.array(Image.open(p+'.png')).astype(float);gz=np.array(Image.open(p+'_z.png').split()[0]).astype(float);vis=(g[...,3]>0)&((gz>=z-2)|(b[...,3]<128)|(gz==0)&(g[...,3]>0)&(z==0));a=np.where(vis,g[...,3]/255,0)[...,None];b[...,:3]=g[...,:3]*a+b[...,:3]*(1-a) if 1 else 0;b[...,3]=np.maximum(b[...,3],a[...,0]*255);z=np.where(vis&(gz>0),gz,z)
    return Image.fromarray(b.astype(np.uint8))
