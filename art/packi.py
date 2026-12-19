import os,glob
from PIL import Image,ImageFilter,ImageEnhance
I='/home/claude/game/img/';N=Image.NEAREST;miss=[]
SPS='human elf dwarf orc halfling ember gnome drake giant cat wrt'.split();CL='knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split()
def sheet(out,F,y0,rows,ml=False,q=82):
    P=[f'{f}_{k:02d}' for f in F for k in range(20)]
    if not all(os.path.exists(p+'_z.png') for p in P):miss.append(out);return
    W=Image.new('RGBA',(2560,y0+rows*256),(0,0,0,0))
    for l,f in enumerate(F):
        for k in range(20):
            p=f'{f}_{k:02d}';W.paste(Image.open(p+'.png').convert('RGBA'),(k%10*256,l*512+k//10*256));z,m=Image.open(p+'_z.png').split()
            put=lambda im,x,y:W.paste(im.resize((128,128),N).convert('RGBA'),(x+k%10*128,y+k//10*128))
            if ml:put(z,0,y0+l*256);put(m,1280,y0+l*256)
            else:put(z,l%2*1280,y0+l//2*256)
    r=W.crop((0,y0,2560,W.height)).convert('RGB').convert('RGBA');W.paste(r,(0,y0));W.save(I+out+'.webp',quality=q,method=4,alpha_quality=86)
if __name__=='__main__':
    import sys;only=sys.argv[1] if len(sys.argv)>1 else ''
    for c in CL:
        if only and c not in only:continue
        for s in SPS:sheet(f'a_{c}_{s}',[f'/tmp/d3/{c}_{s}_{j}' for j in(0,1)],1024,2,True,80)
        for j in(0,1):
            g=lambda q,t:f'/tmp/{"leg2" if t==4 else "g2"}/{q}_{c}_{j}_{t}'
            sheet(f'w_{c}_{j}',[g('w',t) for t in range(5)],2560,3);sheet(f'r_{c}_{j}',[g('m',t) for t in range(1,5)],2048,2)
            for q,n,T,y,r in(('h','k',5,2560,3),('e','e',5,2560,3),('c','c',6,3072,3)):sheet(f'{n}_{c}_{j}',[f'/tmp/w/{q}_{c}_{j}_{t}' for t in range(T)],y,r)
    for f in glob.glob('/tmp/m3/*_11.png'):
        n=os.path.basename(f)[:-7];L=[Image.open(f'/tmp/m3/{n}_{k:02d}.png') for k in range(12)];z=L[0].width;W=Image.new('RGBA',(z*4,z*3))
        for k,m in enumerate(L):W.paste(m,(k%4*z,k//4*z))
        W.save(f'{I}f_{n}.webp',quality=82,method=4)
    for f in glob.glob('/tmp/h3/g_*.png'):
        t=os.path.basename(f)[2:-4];Image.open(f'/tmp/h3/w_{t}.png').convert('RGB').save(f'{I}w_{t}.webp',quality=80)
        m=Image.open(f).convert('RGBA');w=m.width;W=Image.new('RGBA',(w+40,m.height));W.paste(m.crop((w-20,0,w,m.height)),(0,0));W.paste(m,(20,0));W.paste(m.crop((0,0,20,m.height)),(w+20,0));W=W.filter(ImageFilter.GaussianBlur(1.6)).crop((20,0,w+20,m.height));a=W.getchannel('A');W=ImageEnhance.Brightness(W.convert('RGB')).enhance(.5).convert('RGBA');W.putalpha(a);W.save(f'{I}g_{t}.webp',quality=80)
    print('missing',len(miss),miss[:30])
