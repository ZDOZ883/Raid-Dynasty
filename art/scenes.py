from mons import *
R=random
def torch(b,x,y,z,c='#ffb02e',e=60):
    b.cone((x,y,z-.5),(x,y-.1,z),.06,.1,M('#3a2a22'));b.ball((x,y-.1,z+.15),(.13,.13,.22),M(c,0,.4,6));light('POINT',(x,y-.6,z+.3),e,c,.3)
def room(b,fl,wl,wall=True,gap=None,seed=1,w=8,back=5.2):
    R.seed(seed);b.box((0,1,-.35),(40,30,.3),M(gap[0],0,.5,gap[1]) if gap else M('#15121a'),bev=0)
    for i in range(-w,w+1):
        for j in range(-5,6):
            c=R.choice(fl);z=R.uniform(-.05,.03);b.box((i*1.02+(.5 if j%2 else 0),j*1.02,-.1+z),(.98,.98,.22),M(c,0,.85),rot=(0,0,R.uniform(-.02,.02)),bev=.05)
    if wall:
        for k in range(7):
            for i in range(-w,w+1):b.box((i*1.3+(.65 if k%2 else 0),back+R.uniform(-.06,.06),.35+k*.72),(1.26,.5,.69),M(R.choice(wl),0,.9),bev=.06)
def pillar(b,x,y,c,h=5):
    b.box((x,y,.2),(1.1,1.1,.4),M(c,0,.8),bev=.08);b.cone((x,y,.4),(x,y,h),.38,.34,M(c,0,.8));b.tor((x,y,.5),.4,.08,M(c,0,.8))
def portal(b,l,r,c,stone='#5b5568'):
    l=V(l);R.seed(5)
    for i in range(17):
        a=-.35+i*(math.pi+.7)/16;p=l+V((math.cos(a)*r,0,math.sin(a)*r+r*.35));b.box(p,(r*.27,r*.3,r*.24),M(stone,0,.9),rot=(0,-a,0),bev=.06)
        if i%2:b.box(p+V((0,-r*.16,0)),(r*.1,r*.02,r*.1),M(c,0,.4,3),rot=(0,-a+.78,0),bev=0)
    f=l+V((0,.05,r*.35));b.ball(f,(r*.9,.03,r*.9),M(c,0,.5,.1))
    for k in range(3):
        pts=[f+V((math.cos(t*.5+k*2.09)*r*(.1+.1*t)*.82,-.08,math.sin(t*.5+k*2.09)*r*(.1+.1*t)*.82)) for t in range(0,9)]
        b.path(pts,r*.035,r*.09,M('#ffffff' if k==0 else c,0,.4,5))
    b.ball(f+V((0,-.08,0)),r*.14,M('#ffffff',0,.4,8))
def look():cam((0,-9.5,6.2),(0,.9,.75),lens=44)
def wcol(h,s):
    bg=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=hx(h);bg.inputs[1].default_value=s
def warren(b):
    wcol('#b59a7a',.35);room(b,['#6b4d35','#75553a','#5e432e'],['#5a3f2c','#664832','#4e3626']);light('AREA',(-4,-5,8),500,'#ffd9a0',4)
    for x in(-6.3,-5.5,5.4,6.2):b.cone((x,4.6,0),(x+R.uniform(-.2,.2),4.6,3.4),.28,.24,M('#8a5a35'));b.cone((x,4.6,3.4),(x,4.6,4.1),.24,0,M('#a8764a'))
    torch(b,-3.4,4.7,2.6);torch(b,3.4,4.7,2.6)
    b.sheet([[(x,4.75+.06*math.sin(x*5),z) for x in(-1.1,-.4,.4,1.1)] for z in(3.6,2.6,1.6+.1)],M('#a83226',0,.9));skull(b,V((0,4.5,2.9)),.35,'#ffb02e',3)
    for x in(-6.5,6.8):b.cone((x,2.6,0),(x,2.6,1.0),.45,.45,M('#7a4a26'));b.tor((x,2.6,.25),.46,.05,DARK());b.tor((x,2.6,.75),.46,.05,DARK())
def crypt(b):
    wcol('#7f8fc0',.35);room(b,['#5a5f78','#646a84','#50556c'],['#474c66','#525874','#3f445c'],seed=2);light('AREA',(-4,-5,8),430,'#c8d6ff',4)
    for x in(-5.6,5.6):pillar(b,x,3.6,'#6c7290')
    for x in(-2.9,2.9):
        b.box((x,4.4,.45),(1.2,.9,.9),M('#7a809c',0,.8));b.box((x,4.4,1.0),(1.35,1.0,.2),M('#8a90ac',0,.8));b.box((x,3.92,.5),(.12,.06,.5),GOLD());b.box((x,3.92,.6),(.36,.06,.12),GOLD())
        for d in(-.5,0,.5):b.cone((x+d,4.2,1.1),(x+d,4.2,1.35+.1*abs(d)),.07,.07,M('#f1e9d0'));b.ball((x+d,4.2,1.48+.1*abs(d)),(.05,.05,.1),M('#8dffb0',0,.4,8))
        light('POINT',(x,3.6,1.9),55,'#8dffb0',.3)
    b.shell((0,5.1,2.1),1.0,M('#2a2d40'),lambda v:v.y<0 and v.z>-.9) if 0 else skull(b,V((0,4.8,2.7)),.6,'#8dffb0',8)
def webwood(b):
    wcol('#4fa0a0',.35);room(b,['#3c5a48','#466a50','#335040'],['#24403c','#2c4c44','#1e3634'],seed=3);light('AREA',(-4,-5,8),430,'#d0ffe0',4)
    for x,y in((-6.2,3.6),(5.9,3.9),(-2.9,4.7),(3.0,4.8)):b.cone((x,y,0),(x+.3,y,5.5),.65,.4,M('#4a3a34',0,.95));[b.cone((x,y,.5),(x+.9*math.cos(a),y+.9*math.sin(a),0),.25,.08,M('#4a3a34',0,.95)) for a in(0,1.2,3.4,4.6,5.6)]
    for x,y,s,c in((-4.6,4,1.2,'#b06bff'),(4.5,3.4,1,'#59e0d0'),(-6.8,1.6,.8,'#59e0d0'),(.3,4.6,1.5,'#ff6aa0'),(6.9,1.4,.9,'#b06bff')):
        b.cone((x,y,0),(x,y,.9*s),.2*s,.14*s,M('#e9d9b8'));b.ball((x,y,.95*s),(.62*s,.62*s,.32*s),M(c,0,.4,1));light('POINT',(x,y-.9,.8*s),35,c,.3)
def frost(b):
    wcol('#a8d0ff',.5);room(b,['#8fb8dc','#a2c8e8','#80aad0'],['#6f9cc8','#7fabd4','#628fbc'],seed=4);light('AREA',(-4,-5,8),430,'#eaf6ff',4)
    for x,y,s in((-5.8,3.9,1.4),(5.6,3.8,1.5),(-2.6,4.7,.9),(2.8,4.6,1),(7,1.8,.8),(-7,1.6,.8)):
        for k in range(5):a=k*1.3;b.cone((x,y,0),(x+.5*s*math.cos(a),y+.3*math.sin(a),(2.6-.35*k)*s),.36*s,.02,M('#cdeeff',.05,.12),seg=6,smooth=False)
    light('POINT',(0,3,2.5),140,'#59c2ff',.5)
    for i in range(16):b.cone((-8+i*1.05,4.7,5.2),(-8+i*1.05,4.6,4.2-R.random()),.18,0,M('#e6f7ff',0,.1),seg=8)
def cinder(b):
    wcol('#703838',.3);room(b,['#3b3136','#463a3e','#31282d'],['#33292f','#3e3238','#2a2126'],gap=('#ff6a1e',5),seed=6);light('AREA',(-4,-5,8),380,'#ffc8a0',4)
    for x in(-5.4,5.4):pillar(b,x,3.7,'#4a3a40')
    for x in(-2.4,2.4):b.box((x,4.9,2.4),(.9,.3,4.6),M('#ff7a1e',0,.4,4),bev=.1);light('POINT',(x,3.6,1.6),120,'#ff7a1e',.4)
    b.path([(-.9,4.7,3.1),(-1.5,4.6,3.7),(-1.3,4.5,4.4)],.22,.03,M('#15101a'));b.path([(.9,4.7,3.1),(1.5,4.6,3.7),(1.3,4.5,4.4)],.22,.03,M('#15101a'));skull(b,V((0,4.7,2.7)),.65,'#ffb02e',8)
def vault(b):
    wcol('#c0a070',.35);room(b,['#7a6248','#86704f','#6d5640'],['#66503c','#735c44','#5a4634'],seed=7);light('AREA',(-4,-5,8),480,'#ffe6b8',4)
    for x in(-5.5,5.5):pillar(b,x,3.4,'#a58a5c');torch(b,x*.72,4.7,2.8)
    for cx,s in((-2.6,1.1),(2.7,1.2),(0,.8),(-7,.9),(7.1,.9)):
        y=4.2 if abs(cx)<5 else 1.8;b.ball((cx,y,0),(1.3*s,.8*s,.8*s),GOLD())
        for i in range(34):a=R.uniform(0,6.28);u=R.random();b.cone((cx+1.35*s*u*math.cos(a),y+.85*s*u*math.sin(a)-.1,.82*s*math.sqrt(1-u*u)),(cx+1.35*s*u*math.cos(a)+.02,y+.85*s*u*math.sin(a)-.14,.82*s*math.sqrt(1-u*u)+.05),.11,.11,GOLD(),seg=14)
        for c in('#e0405a','#59c2ff'):b.ico((cx+R.uniform(-.7,.7)*s,y-.5*s,.6*s),.15,M(c,.1,.1,.2))
def hollowr(b):
    wcol('#4a3a80',.35);room(b,['#3a3552','#443e60','#312c46'],['#2a2540'],wall=False,gap=('#7a3aff',3),seed=8);b.box((0,9,3),(40,.2,20),M('#1c1436'),bev=0);light('AREA',(-4,-5,8),430,'#d8c8ff',4)
    portal(b,(0,5.2,.8),2.1,'#b06bff','#3d3658');light('POINT',(0,3.2,2.2),160,'#b06bff',.6)
    for x in(-5.6,5.6,-3.6,3.6):
        pillar(b,x,4.2,'#4a4468',R.uniform(2.2,4.2));b.ico((x*1.1,4,4.8+R.random()),.4,M('#4a4468'))
def hall(b):
    wcol('#b08a60',.35);room(b,['#7a4a2a','#86532f','#6d4125'],['#8a6a4a','#95744f','#7d5f42'],seed=9);light('AREA',(-4,-5,8),430,'#ffe0b0',4)
    for x in(-6.5,-3.2,3.2,6.5):b.box((x,4.8,2.6),(.4,.4,5.4),M('#4a2a18'))
    b.box((0,4.8,4.3),(14,.45,.45),M('#4a2a18'));b.box((0,4.75,1.2),(3,.8,2.5),M('#6f6a70',0,.9));b.box((0,4.4,.95),(1.7,.4,1.5),M('#120c10'));b.box((0,4.6,2.6),(3.4,1,.25),M('#4a2a18'))
    for i in range(5):b.cone((-.5+i*.25,4.2,.25),(-.5+i*.25+.05,4.25,.8+.35*math.sin(i*1.6+.5)),.2,.0,M(['#ff7a1e','#ffb02e'][i%2],0,.4,6))
    light('POINT',(0,3.4,1.1),220,'#ff9a3a',.4)
    for x,c in((-4.85,'#27519c'),(4.85,'#b02c44')):b.sheet([[(x+dx,4.85,z-(.35 if abs(dx)<.2 and z<2 else 0)) for dx in(-.75,0,.75)] for z in(4,3,1.9)],M(c,0,.9));b.box((x,4.75,4.05),(1.8,.1,.1),GOLD());b.ball((x,4.75,3.0),(.3,.06,.3),GOLD())
    for x in(-5.4,5.6):
        b.box((x,1.9,.8),(2.6,1.2,.14),M('#8a5a35'));[b.box((x+a,1.9+c,.4),(.14,.14,.8),M('#6b4226')) for a in(-1.1,1.1) for c in(-.4,.4)];b.cone((x,1.9,.87),(x,1.9,1.15),.12,.14,M('#8a6a3a'));b.cone((x+.5,1.8,.87),(x+.5,1.8,1.2),.06,.06,M('#f1e9d0'));b.ball((x+.5,1.8,1.3),(.05,.05,.1),M('#ffb02e',0,.4,8));b.box((x-.6,1.8,.9),(.6,.45,.03),M('#f0e6c8'),rot=(0,0,.3),bev=0)
SCN=dict(warren=warren,crypt=crypt,webwood=webwood,frost=frost,cinder=cinder,vault=vault,hollow=hollowr,hall=hall)
def place(mk,loc,k=1):
    b=mk;b.root.location=V(b.root.location)+V(loc);b.root.scale=V(b.root.scale)*k;return b
def title(b):
    wcol('#4a4a90',.3);room(b,['#4d4a66','#575374','#454260'],['#34304c','#3d3858','#2c2842'],seed=2,w=10,back=7);light('AREA',(-5,-6,7),650,'#ffe0b8',3);light('AREA',(5,-5,5),150,'#8fb0ff',3)
    portal(b,(.9,5.6,1.6),3.1,'#ff5a3c','#565070');light('POINT',(.9,3.8,3),500,'#ff6a3c',.8)
    place(mon('dragon','hit',-30),(1.7,3.2,0),1.35)
    for c,s,p,x,y,a in(('barbarian','orc','wind',-3.5,1.3,62),('knight','human','idle',-1.25,1.0,66),('ranger','halfling','wind',-4.3,-.6,66),('wizard','elf','hit',-2.95,-.9,60),('cleric','dwarf','wind',-1.45,-1.2,50),('rogue','ember','wind',.25,-.9,55)):place(hero(c,s,p,a),(x,y,0),1.05)
def item(n):
    b=B();O=V((0,0,0));D=V((.6,0,.8))
    if n=='sword':sword(b,(-.4,0,-.45),D,1.0)
    if n=='dagger':sword(b,(-.3,0,-.3),D,.55,w=.14)
    if n=='axe':axe(b,(-.3,0,-.35),D)
    if n=='hammer':hammer(b,(-.3,0,-.35),D)
    if n=='mace':mace(b,(-.25,0,-.3),D)
    if n=='bow':bow(b,(0,0,0),(.5,0,.7),(.7,0,-.5),None)
    if n=='staff':staff(b,(-.1,0,-.2),D,'#59c2ff')
    if n=='lute':lute(b,(-.25,0,-.25),D)
    if n in('plate','leather','robe'):
        m={'plate':STEEL(),'leather':M('#8a5530',0,.6),'robe':M('#3a58b0',0,.8)}[n];b.ball((0,0,.1),(.42,.26,.42),m);b.cone((0,0,-.65),(0,0,-.1),.46 if n!='robe' else .6,.36,m);b.tor((0,0,-.12),.37,.05,GOLD())
        for x in(-1,1):b.ball((x*.48,0,.36),(.24,.22,.19),m);b.tor((x*.5,0,.28),.2,.03,GOLD());b.limb((x*.5,0,.25),(x*.62,0,-.15),.14,.16 if n!='robe' else .22,m)
        b.tor((0,0,.46),.17,.05,GOLD());b.ball((0,-.25,.15),.09,M('#ffcf3a' if n!='robe' else '#59c2ff',.3,.2,.4))
    if n=='ring':b.tor((0,0,-.1),.42,.09,GOLD(),(math.pi/2,0,.5));b.ico((0,0,.45),.2,M('#e0405a',.1,.1,.4))
    if n=='amulet':b.tor((0,0,.2),.48,.035,GOLD(),(math.pi/2,0,0),sc=(1,1.15,1));b.ball((0,-.05,-.42),(.24,.1,.28),GOLD());b.ico((0,-.15,-.42),.15,M('#59e0a0',.1,.1,.5))
    if n=='potion':b.ball((0,0,-.2),.42,M('#e0304a',0,.08,.1));b.cone((0,0,.12),(0,0,.5),.15,.14,M('#e8f0ff',0,.1));b.tor((0,0,.5),.15,.04,M('#e8f0ff',0,.1));b.cone((0,0,.5),(0,0,.68),.12,.14,M('#a8764a'))
    if n=='gold':
        for i,(x,z) in enumerate(((-.25,-.3),(.28,-.3),(0,.1))):b.cone((x,.1,z),(x,-.02,z),.34,.34,GOLD(),seg=32);b.tor((x,-.03,z),.26,.03,GOLD(),(math.pi/2,0,0))
    if n=='chest':
        c=mimic;W=M('#8a4f26',0,.6);b.box((0,0,-.2),(1.1,.75,.6),W);b.box((0,0,.28),(1.1,.75,.36),W,bev=.14);[b.box((x,0,-.02),(.12,.8,.98),GOLD(),bev=.1) for x in(-.42,.42)];b.box((0,0,.1),(1.16,.81,.1),GOLD());b.box((0,-.42,.05),(.2,.08,.26),GOLD());b.root.rotation_euler=(0,0,-.5)
    return b
ITEMS='sword dagger axe hammer mace bow staff lute plate leather robe ring amulet potion gold chest'.split()
RC=dict(E='#9aa3ad',D='#4fc26a',C='#4a9dff',B='#b06bff',A='#ffa52e',S='#ff3d4f')
