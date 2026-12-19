import os,glob,sys
from PIL import Image
I='/home/claude/game/img/';SPS='human elf dwarf orc halfling ember gnome drake giant cat'.split();CL='knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split()
BOSS='ogre lich broodqueen giant demon dragon hollow voiddragon kraken sphinx vampire'.split();MP=['idle','walkA','walkB','wind','hit','rec']
n=0
for c in CL:
    for s in SPS:
        o=f'{I}a_{c}_{s}.webp';F=[f'/tmp/a/{c}_{s}_{w}_{k:02d}.png' for w in(0,1) for k in range(16)]
        if not all(os.path.exists(f) for f in F):n+=1;continue
        if os.path.exists(o):continue
        W=Image.new('RGBA',(2048,1024))
        for i,f in enumerate(F):W.paste(Image.open(f),(i%8*256,i//8*256))
        W.save(o,quality=82,method=4,alpha_quality=85)
for f in glob.glob('/tmp/b/*_idle.png'):
    m=os.path.basename(f)[:-9];P=[f'/tmp/b/{m}_{p}.png' for p in MP];z=Image.open(f).size[0];W=Image.new('RGBA',(z*3,z*2))
    for i,p in enumerate(P):W.paste(Image.open(p),(i%3*z,i//3*z))
    W.save(f'{I}f_{m}.webp',quality=82,method=4)
SH='arrow javelin fireball bolt skull spark note cannon hammer leaf holy rock ice sting ember water scream'.split()
W=Image.new('RGBA',(128*17,128))
for i,k in enumerate(SH):W.paste(Image.open(f'/tmp/b/z_{k}.png'),(i*128,0))
W.save(I+'shots.webp',quality=85)
for t in('grotto','tomb','manor'):
    if os.path.exists(f'/tmp/b/s_{t}.png'):Image.open(f'/tmp/b/s_{t}.png').convert('RGB').save(f'{I}{t}.webp',quality=80)
    if os.path.exists(f'/tmp/b/w_{t}.png'):Image.open(f'/tmp/b/w_{t}.png').convert('RGB').save(f'{I}w_{t}.webp',quality=80)
print('missing hero sheets',n)
