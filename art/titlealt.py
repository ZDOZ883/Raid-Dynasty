"""Two other title pictures. b: the party seen from behind, climbing to a huge gate. c: the party at its campfire."""
import sys;A_=sys.argv[1:]
from title4 import *
from title4 import hero,pet,group,wcol_,kit_hx,IR_
import drake
if A_[0]=='b':
    # seen from behind, so the hair needs a back: rows of locks that overlap like shingles
    _hx=named.G['headx']
    def headx_(b,cls,sp,P,h,hair,C,tr,skin):
        _hx(b,cls,sp,P,h,hair,C,tr,skin);n=named.CUR[0] or sp
        L=dict(bel=(.2,.6,3),wyn=(.14,.34,2),vin=(.1,.7,3),mec=(.0,.3,2),coy=(.0,.26,2)).get(n)
        if not L:return
        hm=M0(HR[n],0,.75);RR=random.Random(len(n)+ord(n[0]))
        for k in range(L[2]):
            z0=L[0]-.2*k;m=7-k%2
            for i in range(m):
                a=-1.25+2.5*(i+.5*(k%2)+.25+RR.uniform(-.16,.16))/m;r0=math.sqrt(max(.05,.1849-z0*z0*.8));ln=(.36 if k<L[2]-1 else L[1]*.62)*RR.uniform(.75,1.3);x,y=math.sin(a),math.cos(a)
                p0=h+V((x*r0*.96,y*r0*.96,z0));p1=h+V((x*(r0+.05),y*(r0+.05),z0-ln*.5));p2=h+V((x*r0*(.86 if k<L[2]-1 else .7),y*r0*(.98 if k<L[2]-1 else .86),z0-ln))
                b.path([p0,p1,p2+V((RR.uniform(-.04,.04),0,0))],.135,.012,hm)
    named.G['headx']=headx_
which=A_[0];q=len(A_)>1
import heroes;heroes.SLN=(-.12,-1,0)
reset();setup(540 if q else 1080,1080 if q else 2160,24 if q else 72,False);b=B();st=['#3b3f5c','#454a6a','#333750','#4d5376']
def fire(x,y,z,k=1,e=160):
    for i in range(7):a=i*.9;b.cone((x+.16*k*math.cos(a),y+.1*k*math.sin(a),z),(x+.22*k*math.cos(a+.5),y,z+(.5+.28*(i%3))*k),.14*k,.004,M(['#ff8a2a','#ffb040','#ffd070'][i%3],0,.3,[7,9,11][i%3]))
    b.ball((x,y,z+.1*k),(.24*k,.2*k,.2*k),M('#ff7a20',0,.3,8));light('POINT',(x,y-.25,z+.75*k),e,'#ff9a48',.35)
if which=='b':
    wcol_('#1d2148',.45)
    b.box((0,10,-.3),(60,60,.3),M('#171a2c',0,1),bev=0)
    for i in range(13):
        z=.2*i;y=-5+i*1.05
        for k in range(8):b.box((-5.6+k*1.6+(i%2)*.5,y+3,z-.6),(1.56,6,1.2),M(st[(i*3+k)%4],0,.8),bev=.045)
    # side walls of the stair with torches
    for s in(-1,1):
        for i in range(5):
            y=-3+i*2.8;z=.2*(y+5)/1.05;b.box((s*4.0,y,z+.35),(.8,.8,1.5),M(st[i%4],0,.85),bev=.06);b.cone((s*4.0,y,z+1.1),(s*4.0,y,z+1.4),.18,.34,IR_());fire(s*4.0,y,z+1.42,1,120)
    gy,gz,gr=10.5,7.1,4.5
    b.cone((0,gy+.4,gz),(0,gy+.3,gz),gr+.1,gr+.1,M('#1558c8',0,.4,3.2),60)
    for i in range(7):
        r=gr*(.97-.12*i);p=[(r*(1-.03*k)*math.cos(i*.9+k*.32),gy+.2-.02*i,gz+r*(1-.03*k)*math.sin(i*.9+k*.32)) for k in range(13)];b.path([V(x) for x in p],.15-.013*i,.03,M(['#bfe8ff','#7ecbff','#e8f8ff'][i%3],0,.3,8))
    for i in range(24):
        a=i*math.tau/24;u=V((math.cos(a),0,math.sin(a)));c=V((0,gy-.35,gz))+u*(gr+.55);b.box(c,(1.3,1.6,1.3),M(st[i%4],0,.85),rot=(0,-a,0),bev=.09)
        if i%2==0:b.box(c+V((0,-.86,0)),(.44,.1,.44),M('#9fe0ff',0,.2,18),rot=(0,-a+.785,0),bev=.02)
    # the thing on the other side
    a0=set(bpy.data.objects);drake.dragon_(b);D=M('#0a1030',0,.9);E=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(E)
    for o in [o for o in bpy.data.objects if o not in a0 and o is not E]:
        if o.type!='MESH':continue
        for sl in o.material_slots:
            nd=[n for n in sl.material.node_tree.nodes if n.type=='BSDF_PRINCIPLED'] if sl.material else []
            if not(nd and nd[0].inputs['Emission Strength'].default_value>1):sl.material=D
        if o.parent is None:o.parent=E
    E.location=(0,gy-3.4,2.1);E.scale=(.92,.6,.92)
    for i in range(34):x=R.uniform(-5,5);z=R.uniform(1,12);y=R.uniform(0,9);b.ico((x,y,z),R.uniform(.025,.08),M(['#9fe0ff','#e8f8ff'][i%2],0,.2,16),(i,i,i))
    S=lambda y:.2*int((y+.2+5)/1.05)
    def put(n,x,y,yaw,k,w=0,**kw):hero(n,0,w,(x,y,S(y)),yaw,k,**kw)
    put('bel',-1.8,-2.35,176,1.1,r=(-.52,-.36,1.02),d=(-.05,-.05,1));put('wyn',0,-3.3,186,1.16,w=1,r=(-.68,-.25,.86),d=(-.04,.14,1),l=(.56,-.45,.98));put('vin',1.8,-2.35,190,1.1)
    put('coy',-1.0,.35,170,1.1);put('mec',1.0,.35,192,1.12)
    light('AREA',(-5,-12,7),420,'#ffd0a0',4);light('AREA',(5,-10,6),240,'#ffb98a',4);light('AREA',(0,8.5,9.5),1500,'#58b4ff',4,(0,-3,1))
    cam((0,-14.5,3.4),(0,0,4.05),lens=40)
else:
    wcol_('#1a2350',.5)
    b.box((0,10,-.3),(60,60,.3),M('#2a3a34',0,1),bev=0)
    for i in range(420):
        x=R.uniform(-6,6);y=R.uniform(-5,9)
        if x*x+(y+2.2)**2<7:continue
        h=R.uniform(.12,.34);b.cone((x,y,-.15),(x+R.uniform(-.1,.1),y,h-.1),.05,.004,M(['#3f6a4c','#34583f','#4e7d55'][i%3],0,.9),5)
    for i in range(40):a=R.uniform(0,6.28);r=R.uniform(2.4,3.0);b.ico((r*math.cos(a),-2.2+r*math.sin(a)*.8,-.12),R.uniform(.1,.2),M(st[i%4],0,.9),(i,i,i))
    b.cone((0,-2.2,-.2),(0,-2.2,-.13),2.7,2.6,M('#5a4636',0,1),40)
    # moon, stars, hills, the far gate
    b.ball((2.0,40,23.5),(2.3,.5,2.3),M('#fff3d0',0,.5,5))
    for i in range(90):b.ico((R.uniform(-16,16),44,R.uniform(9,40)),R.uniform(.04,.12),M('#e8f0ff',0,.3,12),(i,i,i))
    for k,(y,c,h) in enumerate(((30,'#232c58',8.5),(22,'#1e2848',6),(15,'#1b2a3c',3.6))):
        for i in range(9):x=-16+i*4+R.uniform(-1,1);b.cone((x,y,-1),(x,y,h*R.uniform(.7,1.2)),5.2,.1,M(c,0,1),7,smooth=False)
    gx,gy,gz=-3.2,20,8.6;b.tor((gx,gy,gz),2.4,.42,M('#3d4468',0,.8),dirz=(0,1,0));b.cone((gx,gy+.1,gz),(gx,gy,gz),2.3,2.3,M('#1a63d8',0,.4,4),40);b.path([(gx+(2.0-.13*k)*math.cos(k*.5),gy-.1,gz+(2.0-.13*k)*math.sin(k*.5)) for k in range(14)],.2,.04,M('#bfe8ff',0,.3,10))
    for s,x,y,h in((-1,-4.6,5.5,7),(1,4.4,6,8),(-1,-5.8,9,9),(1,6,10,9.5),(1,3.2,11,6.5)):
        b.cone((x,y,-.2),(x,y,1.2),.2,.16,M('#3a2a22',0,.9))
        for i in range(4):z=.8+i*h*.19;b.cone((x,y,z),(x,y,z+h*.34),1.5-.28*i,.02,M(['#1f3d38','#254840'][i%2],0,.9),9,smooth=False)
    # a tent behind
    tc=M('#8a3a34',0,.9)
    for s in(-1,1):b.sheet([[(s*1.5+2.6*0,y,0-.1) for y in(4.4,6.8)],[(0,y,2.5) for y in(4.4,6.8)]],tc,.05)
    b.path([(0,4.35,-.1),(0,4.35,2.62)],.05,.05,M('#6a4a30'))
    for s in(-1,1):b.path([(s*1.52,4.36,-.1),(0,4.36,2.54)],.045,.045,M('#e0b050',0,.7))
    b.ball((0,.9,-.1),(3.3,1.5,.95),M('#4a5072',0,.9))
    for i in range(16):a=i*.42;b.ico((-3.1+i*.41,-.5+.25*math.sin(i*2.1),-.05),R.uniform(.16,.3),M(st[i%4],0,.9),(i,i,i))
    for i in range(9):a=i*math.tau/9;b.ico((.5*math.cos(a),-4.3+.4*math.sin(a),-.02),(.14,.12,.11),M(st[i%4],0,.9),(i,i,i))
    for a in(.4,1.6,2.8):b.cone((-.36*math.cos(a),-4.3-.25*math.sin(a),.02),(.36*math.cos(a),-4.3+.25*math.sin(a),.16),.065,.06,M('#4a3020',0,.9))
    fire(0,-4.3,.06,.78,330)
    hero('bel',0,0,(-1.62,-2.9,-.13),30,1.06,l=(.42,-.3,.66));hero('vin',0,0,(1.62,-2.9,-.13),-30,1.04)
    hero('coy',0,0,(-1.72,.75,.78),18,1.1,r=(-.46,-.4,.72),d=(-.25,-.5,-.82),l=(.46,-.4,.72),ld=(.25,-.5,-.82))
    hero('mec',0,0,(1.72,.75,.78),-18,1.12,r=(-.46,-.3,.72),l=(.56,-.36,.86),bu=(.28,-.1,1),bf=(.25,-1,0))
    hero('wyn',0,1,(0,-1.75,-.13),0,1.12,r=(-.68,-.25,.86),d=(-.04,.14,1),l=(.56,-.45,.98))
    light('AREA',(5,-9,9),300,'#9ab4ff',5);light('AREA',(-3,-11,4),150,'#ffc890',4);light('AREA',(0,5,7),380,'#7aa0ff',5,(0,-1,1))
    cam((0,-15.5,2.9),(0,0,3.35),lens=43)
sc=bpy.context.scene;sc.view_settings.exposure=.25;sc.render.threads_mode='AUTO';render(f'/tmp/t/title_{which}.png');print('TITLEOK')
