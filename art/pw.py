import sys,os
from packi import sheet,miss,SPS,I
import tpack3 as T
from multiprocessing import Pool
from PIL import Image
def v(c):
    W=Image.new('RGBA',(2560,3072))
    for j in(0,1):
        for n in(1,2):
            b=j*2+n-1
            for k in range(20):
                p=f'/tmp/cut/{c}_{j}_{n}_{k:02d}';W.paste(Image.open(p+'.png').convert('RGBA'),(k%10*256,b*512+k//10*256));z,m=Image.open(p+'_z.png').split()
                for im,x in((z,0),(m,1280)):W.paste(im.resize((128,128),Image.NEAREST).convert('RGBA'),(x+k%10*128,2048+b*256+k//10*128))
    W.save(I+f'v_{c}.webp',quality=82,method=4,alpha_quality=86)
if __name__=='__main__':
    c='warlock'
    for s in SPS:sheet(f'a_{c}_{s}',[f'/tmp/d3/{c}_{s}_{j}' for j in(0,1)],1024,2,True,80)
    for j in(0,1):
        g=lambda q,t:f'/tmp/{"leg2" if t==4 else "g2"}/{q}_{c}_{j}_{t}'
        sheet(f'w_{c}_{j}',[g('w',t) for t in range(5)],2560,3);sheet(f'r_{c}_{j}',[g('m',t) for t in range(1,5)],2048,2)
        for q,n,TT,y,r in(('h','k',5,2560,3),('e','e',5,2560,3),('c','c',6,3072,3)):sheet(f'{n}_{c}_{j}',[f'/tmp/w/{q}_{c}_{j}_{t}' for t in range(TT)],y,r)
    for cc,n in(('warlock','wyn'),('paladin','bel'),('druid','vin'),('ranger','mec')):sheet(f'a_{cc}_{n}',[f'/tmp/d6/{cc}_{n}_{j}' for j in(0,1)],1024,2,True,80)
    v(c);J=[]
    for cc in('warlock','paladin','druid','ranger'):
        L=T.ORD+[T.NM[cc]]
        for n in(range(4) if cc=='warlock' else [3]):J.append((cc,n,L[n*3:n*3+3]))
    for j in J:T.go(j)
    print('miss',miss,len(os.listdir(I)))
