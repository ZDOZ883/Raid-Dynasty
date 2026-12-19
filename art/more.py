import bpy;import bmesh
from mathutils import Matrix
import sys;sys.path.insert(0,'.')
import scenes
from scenes import *
import kit
P=16.32;_light=kit.light
def plight(kind,loc,e,col='#ffffff',size=2,target=(0,0,1)):
    if kind=='AREA':
        l=bpy.data.lights.new('s','SUN');l.energy=2.6;l.angle=.3;l.color=hx(col)[:3];o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(.75,-.45,0);return o
    for d in(-P,0,P):o=_light(kind,(loc[0]+d,loc[1],loc[2]),e*.9,col,size)
    return o
def mixc(a,b,t):
    f=lambda c:[int(c[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(f(a),f(b)))
def flags(b,fl,seed):
    """worn flagstones of every shape, fitted together; lies flat because nothing runs in courses"""
    import numpy as np
    from scipy.spatial import Voronoi
    g=np.random.default_rng(seed*13+5);y0,y1=-9.5,5.4;n=int(P*(y1-y0)/1.55);Q=np.column_stack([g.uniform(-P/2,P/2,n),g.uniform(y0,y1,n)])
    tile=lambda Q:np.vstack([Q+[k*P,0] for k in(0,-1,1)]+[Q*[1,-1]+[k*P,2*y1] for k in(0,-1,1)]+[Q*[1,-1]+[k*P,2*y0] for k in(0,-1,1)])
    for it in range(4):
        v=Voronoi(tile(Q));Q=np.array([v.vertices[v.regions[v.point_region[i]]].mean(0)*.75+Q[i]*.25 for i in range(n)])
    v=Voronoi(tile(Q));me_=mixc(fl[0],fl[len(fl)//2],.5);base=mixc(me_,'#0c0a10',.5);b.box((0,1,-.2),(60,40,.3),M(base,0,1),bev=0)
    for i in range(n):
        poly=v.vertices[v.regions[v.point_region[i]]];c=poly.mean(0);a=np.arctan2(poly[:,1]-c[1],poly[:,0]-c[0]);poly=poly[np.argsort(a)];z=g.uniform(-.012,.012);t=(g.uniform(-.012,.012),g.uniform(-.012,.012));m=M(mixc(R.choice(fl),me_,.45),0,.92)
        for k in(-1,0,1):
            if abs(c[0]+k*P)>P/2+2:continue
            bm=bmesh.new();R_=[]
            for sh,zz in((.028,-.12),(.03,-.005),(.075,.022)):
                R_.append([bm.verts.new((c[0]+k*P+(q[0]-c[0])*(1-sh/max(.2,np.hypot(*(q-c)))*1.0),c[1]+(q[1]-c[1])*(1-sh/max(.2,np.hypot(*(q-c)))),zz+z+t[0]*(q[0]-c[0])+t[1]*(q[1]-c[1]))) for q in poly])
            N=len(poly)
            for r in range(2):
                for e in range(N):bm.faces.new((R_[r][e],R_[r][(e+1)%N],R_[r+1][(e+1)%N],R_[r+1][e]))
            bm.faces.new(R_[2]);me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();b.add(me,m,Matrix.Identity(4))
    # a low kerb where the wall stands on the floor
    for i in range(14):
        for k in(-1,0,1):
            x=-P/2+(i+.5)*P/14+k*P
            if abs(x)<P/2+1.2:b.box((x,4.92,.02),(P/14-.05,.5,.3),M(mixc(me_,'#000000',.22+.06*(i%3)),0,.9),bev=.05)
def proom(b,fl,wl,wall=True,gap=None,seed=1,w=8,back=5.2):
    R.seed(seed);b.box((0,1,-.35),(60,40,.3),M(gap[0],0,.5,gap[1]) if gap else M('#15121a'),bev=0)
    flags(b,fl,seed)
    if wall:
        bw=P/12
        for r in range(10):
            for i in range(12):
                y=back+R.uniform(-.06,.06);c=R.choice(wl)
                for k in(-1,0,1):
                    x=-P/2+i*bw+(bw/2 if r%2 else 0)+k*P
                    if abs(x)<P/2+1.4:b.box((x,y,.35+r*.72),(bw-.04,.5,.69),M(c,0,.9),bev=.06)
scenes.room=proom;scenes.light=plight
def hollow2(b):
    wcol('#4a3a80',.4);R.seed(8);proom(b,['#3a3552','#443e60','#312c46'],['#2a2540','#332c4c','#241f38'],gap=('#7a3aff',3),seed=8);plight('AREA',(0,0,0),1,'#d8c8ff')
    for x in(-5.6,5.6,0):
        pillar(b,x,4.2,'#4a4468',6);b.ico((x,3.7,2.6),.22,M('#b06bff',0,.2,6));plight('POINT',(x,2.9,2.4),70,'#b06bff',.4)
    for x in(-2.8,2.8):skull(b,V((x,4.75,3)),.5,'#b06bff',8)
H={k:v for k,v in SCN.items() if k not in('hall','hollow')};H['hollow']=hollow2
# ---- new enemies
def shaman(b,pose):
    goblin(b,pose);b.up=b.root;b.cone((0,0,.08),(0,0,1.0),.44,.26,M('#5a2f6e',0,.8),36);b.tor((0,0,.1),.43,.04,GOLD());h=V((0,-.05,1.45))
    for i in range(5):a=(i-2)*.45;b.cone(h+V((.25*math.sin(a),.08,.28)),h+V((.55*math.sin(a),.15,.5+.35*math.cos(a))),.07,.0,M(['#c8372d','#f0c84a','#2aa39a','#f0c84a','#c8372d'][i],0,.8),seg=8)
    R_,L,D=arms3(pose);b.ball(L+V((0,-.12,.22)),.17,M('#8dff5a',0,.3,8 if pose=='hit' else 4))
def bomber(b,pose):
    goblin(b,pose);b.up=b.root;h=V((0,-.05,1.45));b.shell(h,.4,M('#8a5a35',0,.7),lambda v:v.z>.15);b.tor(h+V((0,0,.08)),.39,.05,M('#3d2416'))
    c=V((0,-.15,2.15)) if pose=='idle' else V((0,-.85,1.45));b.ball(c,.4,M('#23232b',.5,.35));b.cone(c+V((0,0,.36)),c+V((.05,0,.56)),.05,.04,M('#d8c090'));b.ico(c+V((.06,0,.62)),.12,M('#ffb02e',0,.3,9))
def barcher(b,pose):
    R_,L,D=bonebody(b,pose);h=V((0,-.04,1.5));skull(b,h,.36,'#6fe3ff');b.shell(h+V((0,.03,.0)),.42,M('#4a5a6b',0,.8),lambda v:v.z>-.7 and(v.y>-.2 or v.z>.6));bow(b,L+V((0,-.1,.1)),(0,0,1),(0,-1,0),R_+V((.1,.35,.2)) if pose=='idle' else None)
def ghoul(b,pose):
    R_,L,D,S=biped(b,'#a9b59a',pose,fat=.85,arm=.08,hand=.1);h=V((0,-.15,1.4));b.ball(h,(.33,.32,.34),S);eyes(b,h,.32,'#ff4a4a',.13,.07,3);b.box(h+V((0,-.29,-.16)),(.24,.08,.1),M('#3a0f14'),bev=.02)
    for x in(-.08,0,.08):b.cone(h+V((x,-.33,-.12)),h+V((x,-.35,-.22)),.03,0,M(BONE),seg=6)
    for H_ in(R_,L):
        for i in(-1,0,1):b.cone(H_,H_+V((i*.07,-.28,-.05)),.035,.0,M(BONE),seg=6)
    b.cone((0,0,.42),(0,0,.68),.3,.24,M('#5a4a3a',0,.95))
def treant(b,pose):
    b.root.scale=(1.2,)*3;W=M('#5f4330',0,.95);hit=pose=='hit';R_,L,D=arms3(pose)
    for x,y in((-.25,-.2 if hit else 0),(.25,.12 if hit else 0)):b.cone((x,y,0),(x*.7,0,.6),.22,.17,W);[b.cone((x,y,.1),(x+.3*math.cos(a),y+.3*math.sin(a),.02),.08,.02,W) for a in(0,1.6,3.1,4.6)]
    b.cone((0,0,.45),(0,0,1.45),.36,.28,W)
    for s,H_ in((V((-.28,0,1.15)),R_),(V((.28,0,1.15)),L)):
        b.path([s,(s+H_)/2+V((.2*(1 if s.x>0 else -1),0,.1)),H_],.12,.09,W)
        for i in(-1,0,1):b.cone(H_,H_+V((i*.14,-.26,.08)),.06,.01,W,seg=6)
    eyes(b,V((0,0,1.12)),.33,'#ffd23a',.13,.075,4);b.box((0,-.31,.88),(.26,.06,.08),M('#1d120c'),bev=.02);random.seed(2)
    for i in range(16):a=i*2.4;r=.12+.028*i;b.ico((r*math.cos(a),r*math.sin(a),1.62+.22*math.cos(i)),random.uniform(.17,.26),M(['#4f8a3a','#6da043','#3f7334'][i%3],0,.8),(a,i,0))
def sprite_(b,pose):
    b.root.location=(0,0,.45);I=M('#bfeaff',.05,.1);hit=pose=='hit';b.ico((0,0,.75),(.3,.28,.36),I,(.2,.3,0));h=V((0,-.03,.8));eyes(b,h,.3,'#1a3a6a',.12,.065,0,.04,-.9)
    for i in range(8):a=i*math.pi/4;p=V((math.cos(a)*.62,.1,.75+math.sin(a)*.62));b.cone(V((0,.05,.75))+(p-V((0,.05,.75)))*.45,p,.1,0,M('#7fd0ff',0,.1,.5),seg=5,smooth=False)
    if hit:b.cone((0,-.45,.75),(0,-1.0,.75),.14,0,M('#e8f9ff',0,.1,3),seg=6)
def hound(b,pose):
    wolf(b,pose,'#5a2420','#2a1618','#ffb02e',6);
    for i in range(6):b.cone((.1*math.sin(i*2),-.35+i*.17,1.08),(.12*math.sin(i*2),-.2+i*.17,1.5-.04*i),.12,0,M(['#ff7a1e','#ffb02e'][i%2],0,.4,5),seg=8)
def cultist(b,pose):
    r=robeghost(b,pose,'#7a1f26','#ffb02e');H_=r[3];b.tor((0,0,.42),.4,.04,GOLD());b.ball(r[1]+V((0,-.1,.3)),.16,M('#ff8a2a',0,.3,8))
    for x in(-1,1):b.path([H_+V((x*.3,0,.3)),H_+V((x*.5,0,.45)),H_+V((x*.5,-.05,.7))],.08,.01,M('#1d1518'))
def slinger(b,pose):
    b.root.scale=(.92,)*3;R_,L,D,S=biped(b,'#b0693a',pose);b.ball((0,-.1,.82),(.24,.2,.3),M('#e8d59a',0,.7));h=V((0,-.1,1.42));b.ball(h,(.3,.32,.28),S);b.cone(h+V((0,-.15,-.05)),h+V((0,-.5,-.1)),.21,.12,S);b.ball(h+V((0,-.5,-.1)),(.13,.1,.1),S);eyes(b,h,.3,'#ffe14a',.16,.07,2,.12,-.7);b.shell(h,.33,M('#2f6f86',0,.8),lambda v:v.z>.3);b.path([(0,.2,.55),(0,.6,.25),(.1,1,.2)],.14,.04,S)
    p=R_+V((0,.3,.55)) if pose=='idle' else R_+V((0,-.5,.2));b.path([R_,(R_+p)/2+V((.08,0,.05)),p],.025,.025,M('#5a3320'));b.ico(p,.13,M('#8a8a94'))
def goldgolem(b,pose):
    golem(b,pose,'#e0a832','#ff4a4a')
    for o in b.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] is M('#5aa7dc',.1,.15):o.data.materials[0]=M('#a8741e',.8,.35)
        elif o.type=='MESH' and o.data.materials and o.data.materials[0] is M('#d9f4ff',0,.1):o.data.materials[0]=M('#e0405a',.1,.1,.3)
        elif o.type=='MESH' and o.data.materials and o.data.materials[0] is M('#e0a832',.1,.15):o.data.materials[0]=M('#e0a832',.8,.3)
def drakeling(b,pose):
    dragon(b,pose,'#2f9a6a','#f0e0a0');b.root.scale=(.78,)*3
def shade(b,pose):
    K=M('#2a2c3c',.8,.35);G_='#b06bff';R_,L,D,S=biped(b,K,pose,fat=1.1,arm=.12,hand=.13);h=V((0,-.04,1.48));b.shell(h,.37,K,lambda v:v.y>-.8 or v.z>.3);b.ball(h,.31,M('#05040a',0,1));b.box(h+V((0,-.33,.03)),(.36,.06,.06),M(G_,0,.3,8),bev=.01)
    for x in(-1,1):b.ball((x*.38,0,1.12),(.2,.2,.16),K);b.cone((x*.4,0,1.2),(x*.58,0,1.5),.07,0,K,seg=6)
    b.path([h+V((0,-.1,.36)),h+V((0,.15,.5)),h+V((0,.45,.35))],.1,.03,M('#5a2a9a',0,.8));sword(b,R_,D,.95,M('#9a5cff',0,.3,2.5));shield(b,L+V((0,-.14,0)),'tower')
def voidling(b,pose):
    b.root.location=(0,0,.35);hit=pose=='hit';K=M('#2a1f4a',0,.5);b.ball((0,0,.85),.42,K);b.ball((0,-.28,.88),(.26,.18,.26),M('#f3e8ff',0,.2,.5));b.ball((0,-.43,.88),(.13,.07,.16),M('#8a2aff',0,.2,5));random.seed(5)
    for i in range(8):a=i*math.pi/4;p=V((.36*math.cos(a),.1,.75+.3*math.sin(a)-.1));b.path([p,p+V((.22*math.cos(a),.1,.2*math.sin(a)-.15)),p+V((.3*math.cos(a+.5),-.25 if hit else .15,.25*math.sin(a)-.4))],.08,.015,K)
NEW=dict(shaman=shaman,bomber=bomber,barcher=barcher,ghoul=ghoul,treant=treant,icesprite=sprite_,hound=hound,cultist=cultist,slinger=slinger,goldgolem=goldgolem,drakeling=drakeling,shade=shade,voidling=voidling)
def prop(b,n):
    W=M('#8a5a35',0,.7)
    if n in('barrel','keg'):
        c=M('#b03226',0,.5) if n=='barrel' else W;b.cone((0,0,0),(0,0,.5),.4,.48,c,24);b.cone((0,0,.5),(0,0,1.05),.48,.4,c,24)
        for z in(.12,.5,.92):b.tor((0,0,z),.47 if z==.5 else .43,.04,DARK())
        if n=='barrel':b.cone((0,0,1.05),(.06,0,1.25),.04,.03,M('#e8d3a0'));b.ico((.07,0,1.3),.1,M('#ffb02e',0,.3,8));skull(b,V((0,-.42,.52)),.2,'#ffb02e',4)
    if n=='crate':
        b.box((0,0,.45),(.9,.9,.9),W,bev=.03)
        for z in(.07,.83):b.box((0,0,z),(.98,.98,.13),M('#6b4226'),bev=.02)
        b.box((0,-.46,.45),(.12,.06,1.0),M('#6b4226'),rot=(0,.78,0),bev=.02)
    if n=='chest':item('chest').root.location=(0,0,.5)
    if n=='shrine':b.box((0,0,.2),(1.2,.9,.4),M('#8a8ea6',0,.8));b.cone((0,0,.4),(0,0,1.0),.3,.2,M('#8a8ea6',0,.8));b.ico((0,0,1.4),.28,M('#59e0d0',0,.2,5))
    if n=='spikes':
        b.box((0,0,.03),(1.7,1.2,.06),DARK(),bev=.02)
        for i in range(4):
            for j in range(3):b.cone((-.6+i*.4,-.38+j*.38,.05),(-.6+i*.4,-.38+j*.38,.6),.09,0,STEEL(),seg=8)
    if n=='nest':
        b.ball((0,0,.3),(.85,.7,.4),M('#4a3a34',0,.95));[b.ball((.45*math.cos(a),.3*math.sin(a)-.1,.62),(.22,.22,.28),M('#e9d9b8',0,.5,.2)) for a in(0,1.3,2.5,3.8,5)];b.ball((0,-.1,.78),(.25,.25,.33),M('#ff8aa0',0,.4,1.5))
PR='barrel crate keg chest shrine spikes nest'.split()
if __name__=='__main__':
    O='/tmp/r';reset();job=sys.argv[1]
    if job=='a':
        setup(288,288,28)
        for n,f in NEW.items():
            for p in('idle','hit'):clear();mstage('x');b=B();f(b,p);b.root.rotation_euler=(0,0,math.radians(-48));render(f'{O}/m_{n}_{p}.png')
        bpy.context.scene.render.resolution_x=bpy.context.scene.render.resolution_y=200
        for n in PR:clear();_light('AREA',(-3,-4,5),330,'#fff0d8',2.5);_light('AREA',(4,-2,2.5),90,'#9fc0ff',3);cam((0,-8,5.4),(0,0,.6),2.3);b=B();prop(b,n);render(f'{O}/o_{n}.png')
    else:
        setup(1632,1050,40,False)
        for n,f in [(k,v) for k,v in H.items() if len(sys.argv)<3 or k==sys.argv[2]]:
            clear();f(B());a=math.radians(35);c=cam((0,5-20*math.cos(a),20*math.sin(a)),(0,5,0),P);render(f'{O}/w_{n}.png')
