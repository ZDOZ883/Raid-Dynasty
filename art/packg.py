import os,sys
from PIL import Image
I='/home/claude/game/img/';SPS='human elf dwarf orc halfling ember gnome drake giant cat'.split()
CL='knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split();N=Image.NEAREST;miss=[]
def put(W,f,x,y,ax,ay,mx=None):
    W.paste(Image.open(f+'.png').convert('RGBA'),(x,y));z,m=Image.open(f+'_z.png').split()
    for im,o in((z,ax),(m,mx)):
        if o is not None:W.paste(im.resize((128,128),N).convert('RGBA'),(o,ay))
def opaque(W,y,h):
    r=W.crop((0,y,W.width,y+h)).convert('RGB').convert('RGBA');W.paste(r,(0,y))
if __name__=='__main__':
  for c in CL:
      for s in SPS:
          F=[f'/tmp/c/{c}_{s}_{j}_{k:02d}' for j in(0,1) for k in range(16)]
          if not all(os.path.exists(f+'_z.png') for f in F):miss.append(c+s);continue
          W=Image.new('RGBA',(2048,1536),(0,0,0,0))
          for i,f in enumerate(F):put(W,f,i%8*256,i//8*256,i%8*128,1024+i//8*128,1024+i%8*128)
          opaque(W,1024,512);W.save(f'{I}a_{c}_{s}.webp',quality=80,method=4,alpha_quality=85)
      for j in(0,1):
          for q,T,n,y0 in(('w',range(5),'w',2560),('m',range(1,5),'r',2048)):
              F=[(t,k,f'/tmp/g/{q}_{c}_{j}_{t}_{k:02d}') for t in T for k in range(16)]
              if not all(os.path.exists(f+'_z.png') for _,_,f in F):miss.append(f'{q}{c}{j}');continue
              H=3328 if q=='w' else 2560;W=Image.new('RGBA',(2048,H),(0,0,0,0))
              for t,k,f in F:l=t-T[0];put(W,f,k%8*256,l*512+k//8*256,l%2*1024+k%8*128,y0+l//2*256+k//8*128)
              opaque(W,y0,H-y0);W.save(f'{I}{n}_{c}_{j}.webp',quality=82,method=4,alpha_quality=88)
  print('missing',len(miss),miss[:60])
