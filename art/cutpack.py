import os
from PIL import Image
for c in 'knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split():
    W=Image.new('RGBA',(2560,3072))
    for j in(0,1):
        for n in(1,2):
            b=j*2+n-1
            for k in range(20):
                p=f'/tmp/cut/{c}_{j}_{n}_{k:02d}';W.paste(Image.open(p+'.png').convert('RGBA'),(k%10*256,b*512+k//10*256));z,m=Image.open(p+'_z.png').split()
                for im,x in((z,0),(m,1280)):W.paste(im.resize((128,128),Image.NEAREST).convert('RGBA'),(x+k%10*128,2048+b*256+k//10*128))
    W.save(f'/home/claude/game/img/v_{c}.webp',quality=82,method=4,alpha_quality=86)
import glob;F=glob.glob('/home/claude/game/img/v_*');print(len(F),sum(map(os.path.getsize,F))/1e6,len(os.listdir('/home/claude/game/img')))
