import sys,os;sys.path.insert(0,'.')
import creatures,scenes,more
from creatures import *
from scenes import B,R,torch,pillar,wcol,look
O='/tmp/b';os.makedirs(O,exist_ok=True);reset();sc=bpy.context.scene
setup(240,240,22);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1
for n in ALLM:
    r=420 if n in BOSS2 else 240;sc.render.resolution_x=sc.render.resolution_y=r
    for p in MP:
        o=f'{O}/{n}_{p}.png'
        if os.path.exists(o):continue
        clear();mstage(n);mon(n,p);render(o)
# projectiles, all pointing right
def shotm(b,n):
    X=V((1,0,0))
    if n=='arrow':b.cone((-.8,0,0),(.6,0,0),.03,.03,M('#e8d3a0'));b.cone((.6,0,0),(.9,0,0),.1,0,STEEL(),seg=8);[b.box((-.7,0,s*.08),(.3,.02,.14),M('#c8372d'),rot=(0,s*.3,0),bev=0) for s in(-1,1)]
    if n=='javelin':b.cone((-.9,0,0),(.55,0,0),.05,.05,M(WOOD));b.cone((.55,0,0),(.95,0,0),.13,0,STEEL(),seg=4,smooth=False);b.tor((.5,0,0),.07,.035,M('#b3261e'),dirz=X)
    if n in('fireball','water','ember'):
        c={'fireball':('#e8fbff','#59c2ff','#2f7fe0'),'water':('#e8ffff','#59d0d8','#2f8fa8'),'ember':('#fff0a0','#ffb02e','#f0501a')}[n];b.ball((.4,0,0),.34,M(c[1],0,.3,3));b.ball((.45,-.2,.05),.18,M(c[0],0,.3,6))
        for i in range(8):a=i*.8;b.cone((.3+.02*i,.25*math.cos(a),.25*math.sin(a)),(-.5-.12*(i%4),.1*math.cos(a),.16*math.sin(a)),.13,0,M(c[1+i%2],0,.3,2.5),seg=8)
    if n=='bolt':b.cone((-.8,0,0),(.3,0,0),.0,.13,M('#59c2ff',0,.3,4),seg=8);b.cone((.3,0,0),(.85,0,0),.2,0,M('#d8f6ff',0,.3,6),seg=6,smooth=False);b.tor((.1,0,0),.22,.03,M('#59c2ff',0,.3,4),dirz=X)
    if n=='skull':
        h=V((.3,0,0));S=M('#a8ff7a',0,.4,1.2);b.ball(h,(.36,.34,.34),S);b.box(h+V((.12,-.05,-.28)),(.3,.3,.16),S,bev=.04)
        for q in(0,.22):b.ball(h+V((.06+q,-.28+q*.5,.04)),(.09,.07,.1),M('#0f2408'))
        for i in range(7):a=i*.9;b.cone((.15,.2*math.cos(a),.22*math.sin(a)),(-.6-.1*(i%3),.1*math.cos(a),.16*math.sin(a)),.12,0,M(['#8dff5a','#4fa82a'][i%2],0,.3,2.5),seg=8)
    if n=='spark':
        b.ico((.2,0,0),.3,M('#fff0a0',0,.2,5));random.seed(2)
        for i in range(9):a=i*.7;p=V((.2+.6*math.cos(a),0,.5*math.sin(a)));m_=V((.2,0,0)).lerp(p,.5)+V((random.uniform(-.12,.12),0,random.uniform(-.12,.12)));b.path([(.2,0,0),m_,p],.05,.015,M(['#ffb02e','#59c2ff','#fff0a0'][i%3],0,.3,5))
    if n=='note':b.ball((-.12,0,-.35),(.27,.16,.2),M('#ffd35a',0,.3,2),(0,-.4,0));b.cone((.12,0,-.3),(.12,0,.6),.045,.045,M('#ffd35a',0,.3,2));b.sheet([[(.12,0,.6),(.12,0,.35)],[(.4,0,.4),(.36,0,.15)],[(.48,0,.1),(.4,0,-.05)]],M('#ff8ab0',0,.3,2))
    if n=='cannon':b.ball((.35,0,0),.3,M('#7de8ff',0,.2,3));b.tor((.35,0,0),.34,.05,GOLD(),dirz=X);[b.ball((.0-.25*i,0,.06*math.sin(i*2)),.17-.035*i,M('#d8d0dc',0,1,0,.8)) for i in range(4)]
    if n=='hammer':hammer(b,(-.25,0,-.2),(.6,0,.6))
    if n=='leaf':
        for i in range(5):b.ball((.5-.24*i,0,.16*math.sin(i*2.1)),(.26,.04,.12),M(['#8dff5a','#6da043','#c8e05a'][i%3],0,.4,1),(0,i*.6,0))
    if n=='holy':
        for i in range(8):a=i*math.pi/4;b.cone((.15,0,0),(.15+(.75 if i%2==0 else .4)*math.cos(a),0,(.75 if i%2==0 else .4)*math.sin(a)),.12,0,M('#ffe28a',0,.3,4),seg=6)
        b.ball((.15,0,0),.2,M('#ffffff',0,.3,6))
    if n=='rock':b.ico((.1,0,0),.48,M('#8a8a94',0,.9),(.3,.4,0));b.ico((.3,-.2,.2),.22,M('#a0a0aa',0,.9))
    if n=='ice':b.cone((-.6,0,0),(.2,0,0),.02,.22,M('#bfeaff',.05,.1),seg=6,smooth=False);b.cone((.2,0,0),(.9,0,0),.22,0,M('#e8f9ff',0,.1,.6),seg=6,smooth=False)
    if n=='sting':b.cone((-.5,0,0),(.8,0,0),.16,0,M('#8dff5a',0,.3,2),seg=10);b.ball((-.5,0,0),.18,M('#4fa82a',0,.4))
    if n=='scream':[b.tor((-.5+.45*i,0,0),.22+.13*i,.045,M('#9fb8ff',0,.3,4),dirz=(1,-.35,0)) for i in range(3)]
SH='arrow javelin fireball bolt skull spark note cannon hammer leaf holy rock ice sting ember water scream'.split()
sc.render.resolution_x=sc.render.resolution_y=128
for n in []:
    clear();light('AREA',(-3,-4,5),300,'#fff0d8',2.5,(0,0,0));light('AREA',(3,-3,1),120,'#9fc0ff',3,(0,0,0));cam((0,-6,.8),(0,0,0),2.1);shotm(B(),n);render(f'{O}/z_{n}.png')
# new dungeons
def grotto(b):
    wcol('#3f90a0',.4);scenes.room(b,['#3f6f78','#4a7f86','#35626c'],['#2a4f5c','#33606c','#234450'],seed=11);scenes.light('AREA',(-4,-5,8),430,'#c8f4ff',4)
    for x,s,c in((-5.9,1.2,'#ff8a7a'),(-2.6,.8,'#f0c84a'),(2.9,1.0,'#e070c0'),(6.1,1.3,'#ff8a7a')):
        for i in range(6):a=i*1.1;b.path([(x,4.3,0),(x+.25*s*math.cos(a),4.2,.6*s),(x+.55*s*math.cos(a),4.1+.2*math.sin(a),(1.1+.25*(i%3))*s)],.12*s,.06*s,M(c,0,.6))
    for x in(-4.3,0,4.4):b.ball((x,4.5,2.6),.22,M('#59e0d0',0,.2,7));scenes.light('POINT',(x,3.6,2.5),70,'#59e0d0',.4)
    for x in(-1.2,1.1):b.sheet([[(x-.5,4.75,9.5),(x+.5,4.75,9.5)],[(x-.42,4.7,5),(x+.4,4.7,5)],[(x-.4,4.6,2.4),(x+.45,4.6,2.4)],[(x-.55,4.5,.3),(x+.55,4.5,.3)],[(x-.7,4.2,-.5),(x+.7,4.2,-.5)]],M('#4f9fb4',0,.12,0,.8))
    for x in(-1.2,1.1):b.ball((x,4.1,0),(1.0,.5,.07),M('#8fd0dc',0,.1));[b.ball((x-.6+.3*i,4.15+.05*(i%2),.08),(.16,.14,.12),M('#d8f0f4',0,.4)) for i in range(5)]
    for i in range(7):b.ball((-6.5+i*2.1,3.4+.3*math.sin(i*2),.08),(.3,.22,.12),M(['#e8d8c0','#d8b0a0'][i%2],0,.5))
def tomb(b):
    wcol('#d0a868',.42);scenes.room(b,['#c09a60','#cca86c','#b48e56'],['#b08a54','#bc965e','#a47f4c'],seed=12);scenes.light('AREA',(-4,-5,8),470,'#ffe8c0',4)
    for x in(-5.6,5.6):
        pillar(b,x,3.7,'#c8a468')
        for z in(1.4,2.2,3.0):b.tor((x,3.7,z),.39,.06,M(['#1f5fa8','#b03a2e','#1f8f7a'][int(z)%3],0,.5))
    for x in(-2.7,2.7):
        b.box((x,4.6,1.1),(1.0,.6,2.2),M('#c8a468',0,.9),bev=.06);h=V((x,4.25,2.6));b.ball(h,(.34,.3,.4),M('#d8b478',0,.8));b.shell(h+V((0,.05,.04)),.42,GOLD(),lambda v:v.z>-.2 and(v.y>-.4 or v.z>.5));[b.box(h+V((s*.4,0,-.35)),(.18,.12,.6),M('#1f4f9a',.2,.5)) for s in(-1,1)];[b.ball(h+V((s*.12,-.28,.05)),.05,M('#59e0d0',0,.2,6)) for s in(-1,1)]
    torch(b,-4.1,4.7,2.6);torch(b,4.1,4.7,2.6);b.ball((0,4.85,3.1),(.75,.08,.75),GOLD());b.ball((0,4.75,3.1),(.3,.06,.3),M('#e0405a',0,.2,1.5))
    for x in(-7,.6,6.8):b.ball((x,2.9,-.05),(1.1,.7,.3),M('#d8b878',0,1))
def manor(b):
    wcol('#6a5a80',.38);scenes.room(b,['#5a3f3a','#644740','#503733'],['#4a3a5a','#524264','#41334f'],seed=13);scenes.light('AREA',(-4,-5,8),400,'#e0d0ff',4)
    for x in(-4.6,0,4.6):
        b.box((x,4.85,3.0),(1.7,.1,2.6),M('#2a1c20',0,.7),bev=.05);b.box((x,4.78,3.0),(1.45,.08,2.35),M('#8fa8e8',0,.3,1.6),bev=.02);b.box((x,4.72,3.0),(.07,.08,2.35),M('#2a1c20'));b.box((x,4.72,3.2),(1.45,.08,.07),M('#2a1c20'));scenes.light('POINT',(x,3.6,2.8),60,'#a8b8ff',.5)
        for s in(-1,1):b.sheet([[(x+s*.75,4.7,4.4),(x+s*1.2,4.6,4.4)],[(x+s*.8,4.65,3.0),(x+s*1.25,4.5,3.0)],[(x+s*.95,4.65,1.6),(x+s*1.3,4.5,1.5)]],M('#8a1f2e',0,.8))
    for x in(-2.3,2.3):
        b.cone((x,4.3,0),(x,4.3,1.5),.07,.05,GOLD())
        for d in(-.3,0,.3):b.cone((x+d,4.3,1.5),(x+d,4.3,1.8),.05,.05,M('#f1e9d0'));b.ball((x+d,4.3,1.95),(.06,.06,.12),M('#b08aff',0,.4,8))
        scenes.light('POINT',(x,3.6,2.0),55,'#b08aff',.3)
    for x in(-6.9,6.9):b.box((x,4.5,1.5),(1.3,.6,3),M('#3a2420',0,.7),bev=.05);[b.box((x-.45+.18*i,4.2,.8+.95*j),(.14,.2,.6),M(['#8a2a2a','#2f6f4a','#2f4f8a','#c89a3a'][(i+j)%4],0,.7),bev=.01) for i in range(6) for j in range(3)]
N3=dict(grotto=grotto)
r0,l0=scenes.room,scenes.light
sc.render.film_transparent=False;sc.render.image_settings.color_mode='RGB';sc.cycles.samples=36
sc.render.resolution_x=1200;sc.render.resolution_y=900
import importlib
fresh=importlib.reload(scenes)
for n,f in N3.items():
    f.__globals__['scenes']=scenes;clear();look();f(B());render(f'{O}/s_{n}.png')
importlib.reload(more)
sc.render.resolution_x=1632;sc.render.resolution_y=1050
for n,f in N3.items():
    f.__globals__['scenes']=more.scenes;more.scenes.room=more.proom;more.scenes.light=more.plight;clear();f(B());a=math.radians(35);cam((0,5-20*math.cos(a),20*math.sin(a)),(0,5,0),16.32);render(f'{O}/w_{n}.png')
print('ALLDONE')
