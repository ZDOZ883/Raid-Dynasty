"""one picture per hero: ten poses, and beneath them the map of cloth, metal and hair"""
import glob,os,sys
from PIL import Image
I='/home/claude/game/img/'
def go(c,s,D='/tmp/tvf'):
    W=Image.new('RGBA',(1800,900))
    for k in range(10):
        p=f'{D}/{c}_{s}_{k}';m=Image.open(p+'.png').convert('RGBA');W.paste(m,(k%5*360,k//5*360));z=Image.open(p+'_z.png').split()[1].resize((180,180),Image.NEAREST);W.paste(Image.merge('RGBA',(z,z,z,Image.new('L',z.size,255))),(k*180,720))
    W.save(f'{I}t_{c}_{s}.webp',quality=82,method=4)
if __name__=='__main__':
    from multiprocessing import Pool
    L=sorted({tuple(os.path.basename(f)[:-4].split('_')[:2]) for f in glob.glob('/tmp/tvf/*_9.png')})
    with Pool(2) as p:p.starmap(go,L)
    print(len(L),sum(os.path.getsize(f) for f in glob.glob(I+'t_*'))/1e6)
