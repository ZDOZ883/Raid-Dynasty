from PIL import Image,ImageDraw,ImageFilter
# name: rects in the 1440x1080 hall
RG=dict(names=[(22,0,368,442)],glass=[(368,128,545,424)],wyrm=[(545,136,893,388)],clock=[(893,114,1068,402)],stars=[(470,0,975,112),(548,0,890,144)],aegis=[(1070,0,1438,424)])
x=0;POS={};F=8
for k,L in RG.items():
    b=(min(r[0] for r in L),min(r[1] for r in L),max(r[2] for r in L),max(r[3] for r in L));POS[k]=(x,*b);x+=b[2]-b[0]+4
H=444;A=Image.new('RGBA',(x,H*3))
for t in range(3):
    im=Image.open(f'/tmp/t/mon_{t+1}.png').convert('RGB')
    for k,L in RG.items():
        X,x0,y0,x1,y1=POS[k];m=Image.new('L',(1440+80,1080+80),0);d=ImageDraw.Draw(m)
        for r in L:d.rectangle((r[0]+40+F,(r[1]+40+F if r[1] else 0),r[2]+40-F,r[3]+40-F),fill=255)
        m=m.filter(ImageFilter.GaussianBlur(F/2.6)).crop((40,40,1480,1120));p=im.convert('RGBA');p.putalpha(m);A.paste(p.crop((x0,y0,x1,y1)),(X,t*H))
A.save('/home/claude/game/img/mon.webp',quality=84,method=6);print(A.size,{k:(v[0],v[1],v[2],v[3]-v[1],v[4]-v[2]) for k,v in POS.items()})
import os;print(os.path.getsize('/home/claude/game/img/mon.webp'))
bg=Image.open('/home/claude/game/img/tav.webp').convert('RGBA');W=Image.new('RGB',(1600,1200))
for i,T in enumerate([(1,0,0,2,0,3),(1,1,1,1,1,1),(2,2,2,2,2,2),(3,3,3,3,3,3)]):
    c=bg.copy()
    for (k,(X,x0,y0,x1,y1)),t in zip(POS.items(),T):
        if t:c.alpha_composite(A.crop((X,(t-1)*H,X+x1-x0,(t-1)*H+y1-y0)),(x0,y0))
    W.paste(c.convert('RGB').resize((800,600)),(i%2*800,i//2*600))
W.save('/tmp/t/mon.png')
