import sys;sys.path.insert(0,'/home/claude/art')
from packg import put,opaque,I,SPS,CL,N
from PIL import Image
import os
miss=[]
def sheet(out,F,y0,rows):
    """F: list of 16-frame prefixes, one per look"""
    P=[f'{f}_{k:02d}' for f in F for k in range(16)]
    if not all(os.path.exists(p+'_z.png') for p in P):miss.append(out);return
    W=Image.new('RGBA',(2048,y0+rows*256),(0,0,0,0))
    for l,f in enumerate(F):
        for k in range(16):put(W,f'{f}_{k:02d}',k%8*256,l*512+k//8*256,l%2*1024+k%8*128,y0+l//2*256+k//8*128)
    opaque(W,y0,rows*256);W.save(I+out+'.webp',quality=82,method=4,alpha_quality=88)
for c in CL:
    for s in SPS:
        F=[f'/tmp/d/{c}_{s}_{j}_{k:02d}' for j in(0,1) for k in range(16)]
        if not all(os.path.exists(f+'_z.png') for f in F):miss.append(c+s);continue
        W=Image.new('RGBA',(2048,1536),(0,0,0,0))
        for i,f in enumerate(F):put(W,f,i%8*256,i//8*256,i%8*128,1024+i//8*128,1024+i%8*128)
        opaque(W,1024,512);W.save(f'{I}a_{c}_{s}.webp',quality=80,method=4,alpha_quality=85)
    for j in(0,1):
        g=lambda q,t:f'/tmp/{"l" if t==4 else "g"}/{q}_{c}_{j}_{t}'
        sheet(f'w_{c}_{j}',[g('w',t) for t in range(5)],2560,3);sheet(f'r_{c}_{j}',[g('m',t) for t in range(1,5)],2048,2)
        for q,n,T,y,r in(('h','k',5,2560,3),('e','e',5,2560,3),('c','c',6,3072,3)):sheet(f'{n}_{c}_{j}',[f'/tmp/w/{q}_{c}_{j}_{t}' for t in range(T)],y,r)
print('missing',len(miss),miss[:40])
