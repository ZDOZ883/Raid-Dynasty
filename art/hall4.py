"""Dungeon halls, third time: seen from low down like the heroes, with deeper walls, light that falls somewhere and things that belong there."""
import sys,os,inspect,math;sys.path.insert(0,'/home/claude/art');argv=sys.argv[:];sys.argv=['x']
import more
src=inspect.getsource(more.flags).replace('y0,y1=-9.5,5.4','y0,y1=-15.5,5.4').replace('/1.55)','/2.1)');exec(src,more.__dict__)
AV=argv;exec(open('/home/claude/art/hall3.py').read().split("if __name__=='__main__':")[0].replace("11.5;s=","16;s="))
argv=AV;ANG=18;O='/tmp/h4';os.makedirs(O,exist_ok=True)
def rep(fn,x):
    for k in(-1,0,1):
        if abs(x+k*W)<W/2+2.4:fn(x+k*W)
def arch(b,x,w,h,c,tr,y=4.78,deep='#0b0910',glow=None):
    """an opening in the wall, with a dressed stone edge"""
    def f(q):
        D=M(deep,0,1) if not glow else M(glow,0,.6,.25)
        b.box((q,y+.02,(h-w/2)/2),(w,.2,h-w/2),D,bev=0);b.cone((q,y+.12,h-w/2),(q,y-.06,h-w/2),w/2,w/2,D,seg=48,smooth=False)
        T=M(tr,0,.85);n=max(3,int((h-w/2)/.5))
        for s in(-1,1):
            for i in range(n):z=(i+.5)*(h-w/2)/n;b.box((q+s*(w/2+.1),y-.08,z),(.3 if i%2 else .24,.34,(h-w/2)/n-.03),T,bev=.04)
        m=9
        for i in range(m):a=(i+.5)*math.pi/m;b.box((q+(w/2+.11)*math.cos(a),y-.08,h-w/2+(w/2+.11)*math.sin(a)),(.28 if i!=4 else .36,.36 if i!=4 else .46,math.pi*(w/2+.1)/m-.02),T,rot=(0,-a,0),bev=.035)
    rep(f,x)
def ledge(b,z,c,y=4.72,d=.4,h=.2):
    n=12
    for i in range(n):rep(lambda q:b.box((q,y,z),(W/n-.03,d,h),M(mixc(c,'#000000',.05*(i%3)),0,.9),bev=.04),-W/2+(i+.5)*W/n)
def chain(b,x,z0,z1,y=4.2,c='#4a464c'):
    n=int((z0-z1)/.16)
    for i in range(n):rep(lambda q:b.tor((q,y,z0-i*.16),.07,.022,M(c,.8,.45),rot=(1.57,0,0) if i%2 else (0,1.57,0)),x)
def box(b,x,y,z,sx,sy,sz,c,bev=.04,rot=(0,0,0),m=0,r=.85,e=0):rep(lambda q:b.box((q,y,z),(sx,sy,sz),M(c,m,r,e),rot=rot,bev=bev),x)
def lamp(b,x,y,z,c,e=60,s=.1):rep(lambda q:b.ball((q,y,z),(s,s,s*1.6),M(c,0,.3,9)),x);plight('POINT',(x,y-.8,z),e,c,.35)
def beam(b,x,c,y=4.3):box(b,x,y,2.6,.34,.34,5.4,c);rep(lambda q:[b.limb((q,y,3.6),(q+s*.95,y,4.75),.11,.11,M(c,0,.85)) for s in(-1,1)],x)
def spill(b,x,y,sx,sy,c,e=0,r=.12):rep(lambda q:b.ball((q,y,.02),(sx,sy,.022),M(c,0,r,e)),x)
def dress(b,th):
    R.seed(41)
    if th=='warren':
        for x in(-7.9,3.0,-3.0):beam(b,x,'#5a3a22')
        box(b,0,4.3,4.85,16.4,.36,.34,'#4a2e1a');arch(b,-5.2,1.7,2.9,0,'#7a5a40');arch(b,5.2,1.7,2.9,0,'#7a5a40')
        for x in(-5.2,5.2):rep(lambda q:[b.ball((q+.3+s*.14,4.62,1.5),.07,M('#ffd23a',0,.2,9)) for s in(-1,1)],x)
        for x,z in((-1.5,3.5),(6.9,3.2)):
            chain(b,x,5.4,z+.6)
            rep(lambda q:([b.cone((q+.34*math.cos(a),4.1+.34*math.sin(a),z-.5),(q+.34*math.cos(a),4.1+.34*math.sin(a),z+.45),.03,.03,M('#4a4248',.7,.5)) for a in [i*math.tau/8 for i in range(8)]],b.cone((q,4.1,z-.56),(q,4.1,z-.48),.4,.4,M('#4a4248',.7,.5)),b.cone((q,4.1,z+.45),(q,4.1,z+.62),.4,.06,M('#4a4248',.7,.5)),b.ball((q,4.1,z-.32),(.16,.16,.15),M('#d8cfb4'))),x)
        box(b,1.7,4.0,.5,1.1,.8,1.0,'#6b4226');box(b,1.85,3.9,1.25,.7,.6,.5,'#7d5030',rot=(0,0,.3))
    elif th=='crypt':
        for x in(-3.4,3.4):arch(b,x,1.5,3.1,0,'#5a6488',glow='#1f3a5c')
        ledge(b,4.2,'#4a5478')
        for x in(8.16,):rep(lambda q:(b.box((q,3.9,.45),(2.2,1.0,.9),M('#5a6488',0,.85),bev=.06),b.box((q,3.9,.98),(2.4,1.15,.2),M('#6b769c',0,.85),bev=.05),b.ball((q,3.75,1.15),(.8,.28,.14),M('#7a86ac',0,.9)),b.ball((q-.85,3.75,1.2),(.17,.17,.15),M('#7a86ac',0,.9))),x)
        for x in(-6.5,6.5):chain(b,x,5.4,3.0,4.4)
        for x in(-1.1,1.1):lamp(b,x,3.7,.35,'#8fe0ff',28,.06);rep(lambda q:b.cone((q,3.7,0),(q,3.7,.26),.07,.06,M('#d8e0f0')),x)
    elif th=='foundry':
        arch(b,-6.0,2.0,3.2,0,'#7a5040',glow='#7a2a10');ledge(b,3.9 if 0 else .35,'#4a3430',4.6,.5,.5)
        for x in(-7.6,-4.4,7.9):box(b,x,4.5,2.7,.52,.5,5.4,'#5a4038',.05)
        for x in(2.2,):rep(lambda q:(b.box((q,3.7,.4),(1.3,.8,.8),M('#4a4448',.6,.5)),b.box((q,3.7,.9),(1.6,.5,.22),M('#6a6d78',.8,.35)),b.cone((q+.8,3.7,.9),(q+1.25,3.7,.95),.14,.02,M('#6a6d78',.8,.35)),b.limb((q-.3,3.6,1.05),(q+.35,3.5,1.15),.05,.05,M('#7a4a26')),b.box((q+.35,3.5,1.16),(.2,.3,.22),M('#9aa0ae',.8,.3))),x)
        chain(b,-2.1,5.4,3.6,4.2);chain(b,5.9,5.4,3.0,4.2);spill(b,.9,2.6,1.4,.8,'#ff7a2a',.6,.4)
    elif th=='frost':
        for x in(-2.2,2.2):arch(b,x,1.7,3.4,0,'#b8dcf6',glow='#2f78c8')
        ledge(b,4.1,'#a8d0f0');arch(b,-7.9,1.6,2.7,0,'#b8dcf6',glow='#2a68b0')
        for x in(0,):rep(lambda q:(b.box((q,4.3,.3),(1.8,.9,.6),M('#a8d0f0',0,.4)),b.box((q,4.5,1.5),(1.3,.4,2.0),M('#9fcdf0',0,.2),bev=.1),b.ball((q,4.3,1.4),(.3,.12,.6),M('#3a6a9a',0,.4))),x)
        for x,y,s in((-4.6,1.0,1.8),(3.8,-2,2.2),(6.9,2.0,1.5),(-1,-6,2.4)):spill(b,x,y,s,s*.75,'#7fbcea',0,.06)
    elif th=='grotto':
        for x in(-5,4.6):arch(b,x,1.9,3.0,0,'#3f7a86',glow='#0f5a68')
        for i in range(26):x=R.uniform(-8,8);z=R.uniform(.3,1.5);rep(lambda q:b.cone((q,4.5,5.4),(q+R.uniform(-.1,.1),4.5,5.4-z),.2,.01,M('#2f6470',0,.6)),x)
        for x,y,s in((-.1,2.6,2.4),(-5.4,-1.5,2.0),(4.6,-4.5,2.6),(6.8,1.2,1.3)):spill(b,x,y,s,s*.7,'#3fa8b4',0,.05)
        for x in(-3.4,7.4):rep(lambda q:(b.box((q,3.9,.5),(1.2,.8,.8),M('#5a4630',0,.9),rot=(0,.14,.2)),b.box((q,3.9,.95),(1.26,.86,.2),M('#8a6a3a',.4,.5),rot=(-.5,.14,.2)),b.ball((q,3.75,.95),(.45,.25,.14),GOLD())),x)
    elif th=='hollow':
        for x in(-2.8,2.8):arch(b,x,1.9,3.9,0,'#4c4470',glow='#1a0f3a')
        rep(lambda q:(b.box((q,4.0,.2),(3.6,1.6,.4),M('#3a3458',0,.8)),b.box((q,4.2,.5),(2.6,1.2,.3),M('#443e66',0,.8))),8.16)
        rep(lambda q:(b.box((q,4.4,1.2),(1.2,.8,.5),M('#2a2444',0,.6)),b.box((q,4.7,2.5),(1.2,.25,2.6),M('#2a2444',0,.6)),[b.cone((q+s*.5,4.7,3.7),(q+s*.6,4.7,4.7),.14,.0,M('#5a4a94',.3,.4),seg=5) for s in(-1,0,1)],[b.box((q+s*.65,4.2,1.6),(.18,.9,.2),M('#5a4a94',.3,.4)) for s in(-1,1)]),8.16)
        ledge(b,4.75,'#332c4c')
        for x,y in((-4.2,1),(1.5,-1.8),(5.5,.4),(-1.2,-5)):rep(lambda q:b.path([(q,y,.03),(q+.7,y-.5,.03),(q+1.1,y-.3,.03),(q+1.9,y-1.1,.03)],.05,.02,M('#9a5aff',0,.3,6)),x)
    elif th=='manor':
        box(b,0,4.75,.7,16.4,.2,1.3,'#3a2430');ledge(b,1.38,'#5a3a3a',4.68,.3,.12);ledge(b,4.95,'#5a3a3a',4.68,.4,.2)
        for i in range(16):box(b,-W/2+(i+.5)*W/16,4.63,.68,.78,.05,.95,'#4a2e38',.02)
        rep(lambda q:(b.box((q,2.4,.035),(0.1,.1,.01),M('#7a1f2e')),),0)
        box(b,0,-4.6,.03,17,3.6,.05,'#6a1f30',0,r=1);[box(b,0,-4.6+s*1.6,.06,17,.14,.03,'#c89a3a',0,m=.3,r=.6) for s in(-1,1)]
        rep(lambda q:(b.box((q,4.45,1.0),(1.9,.5,.16),M('#4a2a26',0,.6)),[b.box((q+s*.75,4.4,.5),(.16,.4,1.0),M('#4a2a26',0,.6)) for s in(-1,1)],b.cone((q-.3,4.4,1.08),(q-.3,4.4,1.5),.12,.16,M('#8a7fb0',.3,.3)),b.ball((q+.4,4.4,1.25),.16,M('#d8cfb4'))),8.16)
    elif th=='spire':
        for x,y,s in((-4,0,1.8),(3.4,-3.4,2.4),(6.4,1.8,1.2)):spill(b,x,y,s,s*.6,'#8fa4d4',0,.05)
        for x in(0.15,):rep(lambda q:(b.cone((q,3.9,0),(q,3.9,.25),1.5,1.4,M('#8a94b0',0,.9),seg=8,smooth=False),b.cone((q,3.9,.25),(q,3.9,.5),1.1,1.0,M('#98a2c0',0,.9),seg=8,smooth=False),b.ico((q,3.9,1.25),.42,M('#cfe0ff',0,.15,2.5)),[b.path([(q+s*.8,3.9,.5),(q+s*.75,3.9,1.2),(q+s*.35,3.9,1.75)],.07,.03,GOLD()) for s in(-1,1)]),x)
        plight('POINT',(.15,3.0,1.4),50,'#cfe0ff',.4)
    elif th=='tomb':
        arch(b,0,2.0,3.0,0,'#d8b478',deep='#3a2410');ledge(b,4.3,'#d0aa6c');ledge(b,4.55,'#b88a4a',4.66,.5,.14)
        for x in(8.16,):arch(b,x,1.2,2.6,0,'#d8b478',deep='#3a2410')
        C=['#1f5fa8','#b03a2e','#1f8f7a','#2a1a12']
        for i in range(30):
            x=-W/2+(i+.5)*W/30;k=i%5;z=3.85
            rep(lambda q:(b.box((q,4.9,z),(.16,.06,.34),M(C[i%4],0,.8),bev=.01) if k in(0,3) else b.ball((q,4.92,z),(.12,.04,.12),M(C[i%4],0,.8)) if k==1 else b.cone((q,4.92,z-.15),(q,4.92,z+.18),.13,0,M(C[i%4],0,.8),seg=3,smooth=False)),x)
        for x in(-4.4,4.5):rep(lambda q:[b.cone((q+d,3.9,0),(q+d,3.9,h*.6),.1,.22,M(c,0,.6)) or b.cone((q+d,3.9,h*.6),(q+d,3.9,h),.22,.1,M(c,0,.6)) for d,h,c in((-.3,.8,'#b0603a'),(.2,1.05,'#c8803f'),(.65,.6,'#8a4a30'))],x)
    elif th=='vault':
        arch(b,0,2.6,3.5,0,'#a07a48',deep='#1a0f06');rep(lambda q:[b.cone((q+i*.36,4.6,0),(q+i*.36,4.6,3.4-abs(i)*.18),.05,.05,M('#c89a3a',.8,.35)) for i in range(-3,4)],0);box(b,0,4.58,1.6,2.6,.1,.14,'#c89a3a',m=.8,r=.35)
        ledge(b,4.5,'#8a6238')
        for x in(-7.9,):rep(lambda q:(b.box((q,4.0,.45),(1.3,.8,.9),M('#7a4a26',0,.8)),b.ball((q,4.0,.95),(.6,.36,.25),GOLD()),b.box((q,4.3,1.35),(1.3,.12,.7),M('#7a4a26',0,.8),rot=(-.2,0,0)),[b.box((q+s*.45,3.58,.45),(.12,.06,.92),GOLD()) for s in(-1,1)]),x)
        for x in(-6.6,6.7):rep(lambda q:(b.limb((q,4.5,0),(q+.25,4.75,2.6),.05,.04,M('#8a5a30')),b.ball((q+.1,4.45,1.5),(.5,.12,.6),M('#8a2a22',.2,.4)),b.ball((q+.1,4.32,1.5),.14,GOLD())),x)
    elif th=='cinder':
        for x in(-7.9,7.9-W if 0 else 4.9):arch(b,x,1.7,3.0,0,'#5a3a38',glow='#a82a08')
        ledge(b,4.6,'#3a2426')
        for x,y in((-5.5,.6),(0,1.8),(2.6,-2.6),(5.8,-.2),(-2.6,-5.2)):
            rep(lambda q:b.path([(q,y,.02),(q+.8,y-.7,.02),(q+1.3,y-.5,.02),(q+2.3,y-1.6,.02)],.1,.03,M('#ff6a1e',0,.3,7)),x)
        plight('POINT',(0,1.0,.6),40,'#ff6a2a',.5);chain(b,-5.4,5.4,3.3,4.3);chain(b,2.1,5.4,3.6,4.3)
    elif th=='webwood':
        for x in(-7.6,-3.1,3.6,7.9):rep(lambda q:[b.path([(q,4.4,5.5),(q+s*.5,4.2,3.9),(q+s*(1.1+.2*s),3.9,2.4 if s>0 else 2.9)],.12,.03,M('#4a5a3a',0,.95)) for s in(-1,1)],x)
        for i in range(34):x=R.uniform(-8,8);z=R.uniform(3.9,5.4);s=R.uniform(.3,.6);c=R.choice(['#2f6a3a','#3f8246','#27583a']);rep(lambda q:b.ico((q,4.3+R.uniform(-.2,.2),z),(s*1.3,s*.6,s),M(c,0,.9),(i,i*2,0)),x)
        for x in(-5.1,1.6):rep(lambda q:([b.limb((q,4.5,3.0),(q+1.3*math.cos(a),4.5,3.0+1.3*math.sin(a)),.012,.012,M('#e8f4ea',0,.5,.6)) for a in [i*math.tau/9 for i in range(9)]],[b.path([(q+r*math.cos(i*math.tau/9),4.5,3.0+r*math.sin(i*math.tau/9)) for i in range(10)],.01,.01,M('#e8f4ea',0,.5,.6)) for r in(.35,.7,1.05)]),x)
        for i in range(16):x=R.uniform(-8,8);rep(lambda q:b.path([(q,4.3,0),(q+.1*math.sin(i),4.2,.3),(q+.25*math.sin(i),4.0,.55)],.05,.01,M('#5fa84a',0,.8)),x)
if __name__=='__main__':
    q=len(argv)>2 and argv[2]=='q';L=argv[1].split(',') if len(argv)>1 and argv[1]!='all' else list(TH_);reset();setup(1632,1050,30,False);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1 if not q else 2
    for th in L:
        o=f'{O}/{"q" if q else "w"}_{th}.png'
        if os.path.exists(o) and not q:continue
        sc.render.film_transparent=False;sc.render.image_settings.color_mode='RGB';sc.render.resolution_x=816 if q else 1632;sc.render.resolution_y=525 if q else 1050;sc.cycles.samples=10 if q else 28;sc.view_settings.exposure=-.05 if th=='frost' else .14
        clear();f=TH_[th];f.__globals__['scenes']=more.scenes;b=B();f(b);litter(b,th);dress(b,th);a=math.radians(ANG);cam((0,5-26*math.cos(a),26*math.sin(a)),(0,5,0),16.32);render(o)
    print('ALLDONE')
