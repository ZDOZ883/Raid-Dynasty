import sys;sys.path.insert(0,'/home/claude/art')
from wear import *
reset();setup(192,192,32);P=dict(frames('knight','sword')[0],lean=0,tw=0,roll=0,x=0,hop=0);G_=[]
def lamp(t):light('AREA',(-3,-4,5),300,'#fff0d8',2.5,t);light('AREA',(3,-3,2.5),120,'#9fc0ff',3,t);light('AREA',(0,4,4),300,'#ffffff',2,t)
for t in(1,4):
    for k in('helm','hood','hat','cloak'):
        clear();c=(0,.1,2.0 if k=='hat' and t==4 else 1.68 if k!='cloak' else .78);lamp(c);b=rig(P);b.root.rotation_euler=(0,0,math.radians(30 if k!='cloak' else 205));b.root.location=(0,0,0)
        helm(b,k,t,0) if k!='cloak' else cloak(b,'knight',P,t,2)
        cam(V(c)+V((0,-6,1.3)),c,{'helm':1.45,'hood':1.4,'hat':1.7,'cloak':1.75}[k] if t<4 else {'helm':2.0,'hood':1.8,'hat':1.35,'cloak':1.9}[k]);render('/tmp/r/hi.png');G_.append(Image.open('/tmp/r/hi.png').convert('RGBA').resize((96,96),Image.LANCZOS))
I='/home/claude/game/img/'
for f,n,g in(('items',21,G_[:4]),('legs',18,G_[4:])):
    m=Image.open(I+f+'.webp').convert('RGBA');W=Image.new('RGBA',(96*(n+4),96));W.paste(m.crop((0,0,96*n,96)),(0,0));[W.paste(x,(96*(n+i),0)) for i,x in enumerate(g)];W.save(I+f+'.webp',quality=90)
W=Image.new('RGB',(768,96),(50,45,56));[W.paste(x,(96*i,0),x) for i,x in enumerate(G_)];W.resize((1536,192)).save('/tmp/t/hi.png')
