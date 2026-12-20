"""three heroes to a file, stacked"""
import os,glob
from PIL import Image
from multiprocessing import Pool
I='/home/claude/game/img/';ORD='human elf dwarf orc halfling ember gnome drake giant cat wrt'.split();NM=dict(paladin='bel',rogue='coy',druid='vin',ranger='mec',warlock='wyn',knight='phi')
def go(a):
    c,n,L=a;W=Image.new('RGBA',(1800,900*len(L)))
    for i,s in enumerate(L):
        for k in range(10):
            p=f'/tmp/tvf/{c}_{s}_{k}';W.paste(Image.open(p+'.png').convert('RGBA'),(k%5*360,i*900+k//5*360));z=Image.open(p+'_z.png').split()[1].resize((180,180),Image.NEAREST);W.paste(Image.merge('RGBA',(z,z,z,Image.new('L',z.size,255))),(k*180,i*900+720))
    W.save(f'{I}t_{c}_{n}.webp',quality=82,method=4)
if __name__=='__main__':
    for f in glob.glob(I+'t_*.webp'):os.remove(f)
    J=[]
    for c in 'artificer barbarian bard cleric druid knight monk paladin ranger rogue sorcerer warden warlock wizard'.split():
        L=ORD+([NM[c]] if c in NM else [])
        for n in range(4):J.append((c,n,L[n*3:n*3+3]))
    with Pool(2) as p:p.map(go,J)
    F=glob.glob(I+'t_*');print(len(F),sum(map(os.path.getsize,F))/1e6)
