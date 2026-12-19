"""Five drafts for the title picture. python3 titlemock.py <1-5> [full]"""
import sys;A_=sys.argv[1:]
from title4 import *
import drake,heroes
heroes.SLN=(-.12,-1,0);N_=A_[0];q=len(A_)<2
reset();setup(540 if q else 1080,1080 if q else 2160,24 if q else 72,False);b=B();st=['#3b3f5c','#454a6a','#333750','#4d5376'];cs,sn=math.cos,math.sin
def E_(c,e):return M(c,0,.3,e)
def fire(x,y,z,k=1,e=160):
    for i in range(7):a=i*.9;b.cone((x+.16*k*cs(a),y+.1*k*sn(a),z),(x+.22*k*cs(a+.5),y,z+(.5+.28*(i%3))*k),.14*k,.004,E_(['#ff8a2a','#ffb040','#ffd070'][i%3],[7,9,11][i%3]))
    light('POINT',(x,y-.25,z+.75*k),e,'#ff9a48',.35)
def slabs(y0,y1,cols=st,z=-.1,w=9):
    b.box((0,10,-.35),(60,60,.3),M('#12131f',0,1),bev=0)
    for j in range(y0,y1):
        x=-w+R.uniform(-.5,.5)
        while x<w:u=R.uniform(1.0,1.9);b.box((x+u/2,j*1.02,z+R.uniform(-.02,.02)),(u-.05,.97,.2),M(R.choice(cols),0,.75),bev=.04);x+=u
def gate(gy,gz,gr,n=24,disc=3.2):
    b.cone((0,gy+.4,gz),(0,gy+.3,gz),gr+.1,gr+.1,E_('#1a63d8',disc),60)
    for i in range(7):
        r=gr*(.97-.12*i);p=[(r*(1-.03*k)*cs(i*.9+k*.32),gy+.2-.02*i,gz+r*(1-.03*k)*sn(i*.9+k*.32)) for k in range(13)];b.path([V(x) for x in p],.15-.013*i,.03,E_(['#bfe8ff','#7ecbff','#e8f8ff'][i%3],8))
    for i in range(n):
        a=i*math.tau/n;u=V((cs(a),0,sn(a)));c=V((0,gy-.35,gz))+u*(gr+.55);b.box(c,(1.3*gr/4.5,1.6,1.3),M(st[i%4],0,.85),rot=(0,-a,0),bev=.09)
        if i%2==0:b.box(c+V((0,-.86,0)),(.4,.1,.4),E_('#9fe0ff',18),rot=(0,-a+.785,0),bev=.02)
def dragon(loc,yaw,k,**kw):
    db=B();drake.dragon_(db,**kw);o=db.root;o.location=loc;o.rotation_euler=(0,0,math.radians(yaw));o.scale=(k,)*3;return db
ready=dict(r=(-.68,-.25,.86),d=(-.04,.14,1),l=(.56,-.45,.98));expo=.25
if N_=='3':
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
if N_=='1':
    wcol_('#0c0a18',.35);slabs(-9,10,['#2c2a3c','#343046','#262436','#3a364c'])
    b.box((0,.5,.72),(2.9,1.7,1.46),M('#3a364c',0,.8),bev=.08);b.box((0,-.6,.3),(3.7,1.0,.62),M('#343046',0,.8),bev=.08)
    hero('wyn',0,1,(0,.25,1.46),0,1.18,wing=1,**dict(ready,l=(.62,-.5,1.25)));hero('bel',0,0,(-.78,-2.5,0),-6,.98,l=(.36,-.34,.66));hero('vin',0,0,(.72,-2.5,0),8,.96)
    hero('coy',0,0,(-2.02,-1.9,0),-20,.98,r=(-.5,-.42,.82),d=(-.42,-.3,.86),l=(.46,-.42,.8),ld=(.42,-.3,.86));hero('mec',0,0,(2.0,-1.9,0),18,1.0,r=(-.46,-.3,.72),l=(.56,-.36,.86),bu=(.28,-.1,1),bf=(.25,-1,0))
    bk=M('#0d0a16',0,.8)
    def beast(x,y,z,s,c,h):
        b.ball((x,y,z),(.62*s,.5*s,.6*s),bk);b.ball((x,y+.35*s,z-.75*s),(1.15*s,.6*s,.72*s),bk);b.cone((x,y+.3,z-3.4*s),(x,y+.3,z-.6*s),.75*s,1.0*s,bk);b.ball((x,y-.32*s,z-.2*s),(.4*s,.36*s,.3*s),bk)
        for i in range(11):a=-.15+i*.344;b.cone((x+.95*s*cs(a),y+.3*s,z-.75*s+.55*s*sn(a)),(x+1.5*s*cs(a),y+.35*s,z-.7*s+1.0*s*sn(a)),.2*s,.01,bk)
        for k in(-1,1):
            b.box((x+k*.24*s,y-.48*s,z+.06*s),(.2*s,.04,.075*s),E_(c,14),rot=(0,k*.38,0),bev=.01)
            if h:b.path([V((x+k*.4*s,y,z+.35*s)),V((x+k*.75*s,y,z+.7*s)),V((x+k*.6*s,y,z+1.15*s))],.13*s,.01,bk)
        for i in range(5):b.cone((x+(-.2+.1*i)*s,y-.64*s,z-.22*s),(x+(-.2+.1*i)*s,y-.68*s,z-.38*s),.04*s,.002,M('#b9a99a',0,.5))
    for i,(x,y,z,s) in enumerate(((-2.5,3.4,3.4,1.1),(2.5,3.5,3.6,1.15),(0,4.6,4.5,1.7),(-1.5,6.5,6.2,1.2),(1.7,6.5,6.4,1.1),(-3.3,6,6.1,1.2),(3.4,6,5.9,1.3),(-2.9,1.2,1.8,.85),(2.95,1.2,1.9,.85))):beast(x,y,z,s,['#ff3a2a','#ffb02e','#ff3a2a','#c455ff'][i%4],i%3!=1)
    light('POINT',(0,-.75,1.5),120,'#ff5a3a',.4);light('AREA',(-3,-11,6),420,'#ffd8b8',3);light('AREA',(0,9,10),420,'#8a4aff',5,(0,0,4));light('AREA',(5,-7,3),160,'#ff9a6a',3);cam((0,-15.5,3.4),(0,0,3.35),lens=43)
if N_=='2':
    wcol_('#141a38',.4);slabs(-11,9)
    for i,(y,z) in enumerate(((-.7,.6),(.2,1.15),(1.4,1.5))):b.box((0,y+3,z/2-.05),(9,6,z),M(st[i],0,.8),bev=.06)
    gate(4.6,4.55,3.35)
    for s in(-1,1):
        for y,h in((2.4,9),(-1.6,9)):
            x=s*(3.6 if y>0 else 3.15);b.cone((x,y,0),(x,y,.5),.75,.66,M(st[1],0,.85),8,smooth=False);b.cone((x,y,.5),(x,y,h),.48,.44,M(st[3],0,.85),16);b.cone((x-s*.5,y-.5,2.6),(x-s*.5,y-.5,2.9),.07,.2,IR_());fire(x-s*.5,y-.5,2.95,.7,90)
    hero('wyn',3,1,(0,-4.0,0),4,1.2,r=(-.74,-.2,.95),d=(-.12,.1,1),l=(.62,-.5,.9));hero('bel',3,0,(-1.72,-2.1,0),10,1.04,l=(.34,-.34,.66));hero('vin',5,0,(1.7,-2.1,0),-10,1.02)
    hero('coy',5,0,(-1.95,.5,1.15),8,1.08,r=(-.52,-.42,.82),d=(-.42,-.3,.86),l=(.5,-.42,.8),ld=(.42,-.3,.86));hero('mec',3,0,(1.9,.5,1.15),-8,1.1,r=(-.46,-.3,.72),l=(.56,-.36,.86),bu=(.28,-.1,1),bf=(.25,-1,0))
    for i in range(50):b.ico((R.uniform(-3.4,3.4),R.uniform(-5,3.8),R.uniform(.3,8.5)),R.uniform(.02,.07),E_(['#9fe0ff','#e8f8ff'][i%2],18),(i,i,i))
    light('AREA',(0,3.9,5),1500,'#58b4ff',5,(0,-6,0));light('AREA',(-4,-11,6),460,'#ffe0c0',3.4);light('AREA',(5,-8,3),190,'#ffb98a',3);cam((0,-15.5,2.6),(0,0,3.25),lens=43)
if N_=='3':
    wcol_('#140e22',.4);b.box((0,10,-.35),(60,60,.3),M('#12131f',0,1),bev=0);sc_=['#33283e','#3c2f48','#2b2236','#44364f']
    for i in range(11):
        for k in range(8):b.box((-5.6+k*1.6+(i%2)*.5,-5+i*.8+4,.17*i-.6),(1.56,8,1.2),M(sc_[(i*3+k)%4],0,.8),bev=.045)
        if i:b.box((0,-5+i*.8+.02+4,.17*i+.005),(2.3,8,.03),M('#6b1a26',0,.9),bev=0)
    IR=M('#23222c',.75,.35);IL=M('#4a4658',.8,.3);GL=E_('#b04aff',9);GD=M('#8a6a34',.85,.35);TH_=M('#2b2236',0,.8);y=6.2;z=1.9
    b.box((0,y+1.3,z+3.4),(4.2,.6,7.4),TH_,bev=.1)
    for i in range(7):x=-2.1+.7*i;h=1.3+1.5*(1-abs(i-3)/3.4);b.cone((x,y+1.3,z+7.0),(x*1.25,y+1.3,z+7.0+h),.32,.02,IR,seg=6,smooth=False)
    for s in(-1,1):b.box((s*2.1,y-.2,z+1.5),(.7,3,.4),TH_,bev=.08);b.box((s*2.1,y-1.5,z+.7),(.6,.5,1.5),TH_,bev=.08);b.ball((s*2.1,y-1.7,z+1.75),(.34,.34,.34),GL)
    b.box((0,y-.1,z+.6),(3.6,2.6,1.2),TH_,bev=.1)
    # the one who sits there
    b.ball((0,y,z+3.1),(1.25,.85,1.35),IR);b.ball((0,y-.25,z+3.5),(1.15,.72,.85),IL);b.ico((0,y-.98,z+3.3),.26,GL);b.box((0,y-.45,z+1.95),(1.7,.9,.45),IL,bev=.1)
    for s in(-1,1):
        b.ball((s*1.45,y-.05,z+4.1),(.75,.7,.62),IL);[b.cone((s*(1.35+.3*i),y,z+4.5-.12*i),(s*(1.5+.5*i),y+.1,z+5.35-.3*i),.16,.01,IR) for i in range(3)]
        b.limb(V((s*1.6,y-.1,z+3.8)),V((s*2.15,y-.2,z+2.3)),.36,.32,IR);b.limb(V((s*2.15,y-.2,z+2.3)),V((s*2.05,y-1.6,z+2.15)),.34,.36,IL);b.ball((s*2.02,y-1.85,z+2.12),(.36,.36,.3),IR)
        b.limb(V((s*.65,y-.3,z+1.7)),V((s*1.05,y-1.9,z+1.75)),.5,.42,IR);b.limb(V((s*1.05,y-1.9,z+1.75)),V((s*1.0,y-2.0,z+.1)),.4,.42,IL);b.ball((s*1.05,y-2.0,z+1.8),(.44,.4,.42),IL);b.ball((s*1.0,y-2.25,z+.1),(.42,.62,.26),IR)
    h=V((0,y-.35,z+5.15));b.ball(h,(.72,.72,.82),IL);b.box(h+V((0,-.68,-.02)),(.95,.14,.13),M('#050308',0,1),bev=.03);b.box(h+V((0,-.62,-.42)),(.1,.22,.75),IR,bev=.02)
    for s in(-1,1):b.box(h+V((s*.25,-.75,-.01)),(.26,.06,.085),E_('#d07aff',22),rot=(0,s*.2,0),bev=.02);b.path([h+V((s*.6,0,.35)),h+V((s*1.25,0,.75)),h+V((s*1.2,-.1,1.7))],.2,.015,IR)
    for i in range(5):b.cone(h+V((-.4+.2*i,-.15,.7)),h+V((-.5+.25*i,-.15,1.15+.18*(i==2))),.1,.01,GD)
    heroes.slab(b,V((3.15,y-2.4,z+3.7)),V((0,0,-1)),3.4,0,.95)
    for i in range(34):b.ico((R.uniform(-4,4),R.uniform(0,5),R.uniform(1,10)),R.uniform(.025,.08),E_(['#c98aff','#ff9ac0'][i%2],14),(i,i,i))
    for s in(-1,1):
        for yy in(-2.6,1.2):fire(s*3.0,yy,.17*int((yy+5)/.8)+1.0,.8,130);b.cone((s*3.0,yy,0),(s*3.0,yy,.17*int((yy+5)/.8)+1.0),.1,.22,IR_())
    S=lambda y:.17*int((y+5)/.8+.01)
    for n,wi,x,yy,ya,kw in(('wyn',1,0,-3.2,184,ready),('bel',0,-1.05,-2.4,176,{}),('vin',0,1.1,-2.4,186,{}),('coy',0,-.55,-.8,178,{}),('mec',0,.6,-.8,186,{})):hero(n,0,wi,(x,yy,S(yy)),ya,.68,**kw)
    light('AREA',(-5,-9,8),520,'#ffc8a0',4,(0,2,3));light('AREA',(5,-6,9),420,'#c090ff',4,(0,4,5));light('AREA',(0,9,11),900,'#a04aff',4,(0,2,4));cam((0,-14.5,2.9),(0,0,3.75),lens=42);expo=.5
if N_=='4':
    wcol_('#f0905a',.75);b.box((0,20,-.5),(90,90,.3),M('#5a4a4a',0,1),bev=0)
    b.ball((-1.4,46,15.5),(5.2,.5,5.2),E_('#ffe2a0',4))
    for k,(y,c,h) in enumerate(((38,'#c86a5a',9),(30,'#9a4a58',7),(22,'#6a3a54',4.6))):
        for i in range(9):x=-18+i*4.5+R.uniform(-1,1);b.cone((x,y,-1),(x,y,h*R.uniform(.7,1.2)),5.6,.1,M(c,0,1),7,smooth=False)
    for i in range(12):b.ball((R.uniform(-14,14),40,R.uniform(17,30)),(R.uniform(1.5,4),.4,R.uniform(.25,.6)),E_('#ffc09a',1.6))
    k_=1.15;dragon((0,-5.3,-4.55),0,k_,mouth=0);W=lambda x,y,z:V((0,-5.3,-4.55))+k_*(V((0,3.3,4.7))+1.25*V((x,y,z)));sk=M('#8a2420',0,.6);lid=M('#8f2a22',.05,.55);dk=M('#3a0c0e',0,.8)
    for s_ in(-1,1):
        b.ball(W(s_*.47,-.52,.27),(.25,.2,.21),lid);b.path([W(s_*.33,-.655,.21),W(s_*.47,-.69,.17),W(s_*.6,-.62,.23)],.022,.022,dk)
    b.ball((0,3.3,.2),(3.5,2.8,1.9),sk)
    for i in range(5):b.cone((0,2.0+.6*i,1.95+.1*i),(0,2.3+.6*i,2.6+.12*i),.2,.01,M('#2a1a1c',0,.6))
    for i in range(22):x=R.uniform(-4,4);b.ico((x,R.uniform(-1,3) if abs(x)>2.2 else 6,-.1),R.uniform(.1,.3),M(['#6a5555','#7a6260'][i%2],0,.9),(i,i,i))
    for i in range(150):
        r=abs(R.gauss(0,.32));a=R.uniform(0,6.28);x,y=-1.05+r*cs(a)*1.3,-4.75+r*sn(a)*.7;z=-.34+max(0,.36-.45*r)*R.uniform(.5,1);n=V((R.uniform(-.5,.5),R.uniform(-.5,.2),1)).normalized();b.cone(V((x,y,z)),V((x,y,z))+n*.025,.085,.085,M('#ffc83a',.9,.25),12)
    hero('wyn',0,1,tuple(W(0,.42,.6)),4,1.12,r=(-.6,-.3,1.02),d=(-.04,-.06,-1),l=(.6,-.4,.95));hero('bel',0,0,(-1.95,1.5,1.72),14,1.0,l=(.42,-.3,.66));hero('vin',0,0,(1.95,1.5,1.72),-14,.98)
    hero('coy',0,0,(-1.8,-3.7,-.35),24,.94,r=(-.4,-.4,.8),d=(-.25,-.5,-.82),l=(.42,-.5,.95),ld=(.25,-.5,-.82));hero('mec',0,0,(1.75,-3.7,-.35),-18,.94,r=(-.46,-.3,.72),l=(.5,-.42,.86),bu=(.2,-.1,1),bf=(.25,-1,0))
    light('AREA',(-3,14,10),2600,'#ffb060',5,(0,0,2));light('AREA',(-5,-11,8),800,'#ffe0c0',5);light('AREA',(6,-9,4),300,'#ffb0a0',4);cam((0,-15.5,3.0),(0,0,3.2),lens=43);expo=.0
if N_=='5':
    wcol_('#1a1230',.45);slabs(-9,12,['#3a3048','#443852','#30283e','#4d405c'])
    dragon((-.62,-.8,.75),-56,.76,wing=0);b.box((3.4,.9,1.0),(6.2,2.6,2.15),M('#443852',0,.8),bev=.12);b.box((2.6,-1.5,.35),(5,2.4,.78),M('#3a3048',0,.8),bev=.08)
    M0_=V((.5,-.2,4.0));P_=V((-.5,-3.2,2.05));FC=[('#ff4a12',6,.34),('#ff8a1e',9,.22),('#ffd45a',15,.12)]
    def strand(pts,j,wd):
        for c,e,w in FC:
            for n in range(5):
                o=V((R.uniform(-1,1),0,R.uniform(-1,1)))*j*(w/.34);L=[]
                for t in range(11):
                    q=t/10*(len(pts)-1);m=min(int(q),len(pts)-2);f=q-m;L.append(pts[m].lerp(pts[m+1],f)+o*(t/10)+V((math.sin(t*1.3+n*2)*.09,-.12*(.34-w)*4,math.cos(t*1.1+n*1.7)*.09))*(t/10*1.4+.2))
                b.path(L,w*wd[0],w*wd[1],E_(c,e))
    strand([M0_,M0_.lerp(P_,.5)+V((0,0,.08)),P_],.22,(.55,1.25))
    strand([P_,V((-1.3,-3.3,3.0)),V((-2.2,-3.2,3.5)),V((-3.4,-3.0,3.3))],.45,(1.2,.25));strand([P_,V((.1,-3.0,1.1)),V((-.9,-2.4,.45)),V((-3.2,-2.2,.5))],.35,(1.1,.2))
    for i in range(40):t=R.random();c=M0_.lerp(P_,t)+V((R.uniform(-.9,.5),R.uniform(-.5,.3),R.uniform(-.6,.9)));b.ico(c,R.uniform(.02,.06),E_('#ffd45a',16),(i,i,i))
    hero('wyn',0,1,(-1.5,-3.6,0),52,1.2,r=(-.12,-.82,1.2),d=(-.05,-.12,1),l=(.6,-.3,1.35),lean=.12,step=.3,leg='wide')
    hero('mec',0,0,(1.9,-1.9,.74),-24,.92,r=(-.46,-.3,.72),l=(.5,-.42,.86),bu=(.2,-.1,1),bf=(.25,-1,0));hero('vin',0,0,(.85,-1.9,.74),-20,.9)
    hero('bel',0,0,(.55,-4.2,0),-22,.94,l=(.36,-.34,.66));hero('coy',0,0,(1.7,-4.2,0),-26,.94,r=(-.5,-.42,.82),d=(-.42,-.3,.86),l=(.46,-.42,.8),ld=(.42,-.3,.86))
    light('POINT',(-.2,-4.6,2.9),190,'#ff8a3a',.6);light('AREA',(-4,-11,6),460,'#ffd8b8',3.4);light('AREA',(0,9,9),1000,'#8a6aff',4,(0,0,2));cam((0,-15.5,2.6),(0,0,3.15),lens=43)
sc=bpy.context.scene;sc.view_settings.exposure=expo;sc.render.threads_mode='AUTO';render(f'/tmp/t/title_m{N_}.png');print('TITLEOK')
