"""Bodies with nothing on their heads or backs. Hats and capes become their own layers."""
import sys,os;sys.path.insert(0,'/home/claude/art')
import body as BD
from body import *
M0=M
def pact(b,P,C,tr):
    """the long coat, and the arm that came with the deal"""
    cs,sn=math.cos,math.sin;GL=M(tr,0,.3,5);FL=M('#2a1b40',0,.5);FD=M('#1a1028',0,.55);IV=M('#e9dfc8',0,.45);Lr=M('#1f1826',0,.7);Sh=M('#d8d0c4',0,.85);up=b.up
    b.ball((0,0,.905),(.35,.282,.365),Lr)
    # shirt, lapels, collar
    b.sheet([[(-.12,-.27,1.14),(0,-.3,1.13),(.12,-.27,1.14)],[(-.07,-.3,.94),(0,-.31,.94),(.07,-.3,.94)],[(-.02,-.31,.76),(0,-.315,.76),(.02,-.31,.76)]],Sh,.02)
    for s in(-1,1):
        b.sheet([[(s*.13,-.27,1.18),(s*.3,-.17,1.2)],[(s*.1,-.315,1.0),(s*.25,-.25,1.0)],[(s*.03,-.33,.78),(s*.12,-.31,.8)]],Lr,.025)
        for i in range(4):a=1.57+s*(.2+.34*i);b.box((.29*cs(a),.26*sn(a)+.02,1.28),(.13,.03,.17),C,rot=(-.2*sn(a),.2*cs(a),a+1.57),bev=.015)
    b.tor((0,0,.7),.325,.045,Lr,sc=(1,.92,1));b.box((0,-.325,.7),(.12,.04,.1),M('#b9bcc8',.8,.3),bev=.02)
    # the cloak: hung from the shoulders, open in front, with a dark hem
    run=P['leg']=='run';fl=(.34 if run else .05)+max(0,P['lean'])*.5;tw_=P['step']*.25
    def row(q,k=1.):
        o=[]
        for i in range(29):
            t=i/28;a=.1+(math.pi-.2)*t;f=cs(i*1.57)*.034*q;rx=.37+.2*q**.8+f;ry=.2+.2*q**.9+f;o.append((-rx*cs(a)*k+tw_*q*.3,.07+(ry*sn(a)**.8+fl*q**1.6*(.35+.65*sn(a)))*k,1.235-.05*abs(2*t-1)**2-(1.03-(.22 if run else 0))*q+.012*cs(i*1.57)*q))
        return o
    Q=[0,.08,.22,.4,.6,.78,.86];b.sheet([row(q) for q in Q],C,.035);b.sheet([row(q,1.004) for q in(.855,.93,1)],Lr,.04)
    b.path([V(p) for p in row(.855,1.012)],.013,.013,M(tr,.2,.4))
    for s in(-1,1):b.path([(s*.36,.07,1.19),(s*.34,-.08,1.23),(s*.24,-.2,1.22)],.06,.05,C);b.ball((s*.2,-.26,1.185),(.05,.035,.05),M('#c9a24a',.8,.3))
    b.path([(-.2,-.28,1.175),(0,-.315,1.13),(.2,-.28,1.175)],.015,.015,M('#c9a24a',.8,.3))
    if P.get('wing'):
        # half a devil: one wing, torn out through the cloak on the claw's side
        u=P['wing'];o=V((.2,.22,1.16));k=lambda x,y,z:o+V((x*u,y*u,z*u));Mb=M('#1c1524',0,.6);Rd=M('#ff4a3a',0,.3,5);el=k(.42,.22,.78);tp=[k(1.5,.3,1.22),k(1.62,.42,.5),k(1.28,.46,-.02),k(.72,.4,-.34)]
        b.limb(o,el,.075,.055,FL);b.cone(el,el+V((-.04,0,.2))*u,.045,.004,IV,seg=8)
        for t in tp:m_=el.lerp(t,.5)+V((0,.06,.1))*u;b.path([el,m_,t],.04,.01,FD)
        E=[o]+[];fan=tp+[o+V((.06,.02,-.3))*u]
        for a,c in zip(fan,fan[1:]):
            mid=a.lerp(c,.5).lerp(el,.22);rows=[]
            for g in range(6):
                f=g/5;q0=el.lerp(a,f);q1=el.lerp(c,f);qm=el.lerp(mid,f)+V((0,.05*f,0));rows.append([q0,q0.lerp(qm,.6),qm,q1.lerp(qm,.6),q1])
            b.sheet(rows,Mb,.016)
        for t in tp:b.ball(t,(.03,.03,.03),Rd)
    # the arm: too long, too strong, and lit from inside
    S,e,H=map(V,IK.arm(P,1));w=(H-e).normalized();sd=w.cross(V((0,0,1)));sd=sd.normalized() if sd.length>.1 else V((1,0,0));nn=sd.cross(w).normalized()
    b.ball(S,(.2,.2,.19),FL);b.limb(S,e,.165,.15,FL);b.limb(e,H,.165,.19,FL);b.ball(e,.175,FD);b.ball(H+w*.05,(.21,.21,.2),FL)
    for i in range(3):b.cone(S+V((.06+.07*i,.05,.12-.04*i)),S+V((.2+.12*i,.12,.36-.12*i)),.06,.005,IV,seg=8)
    for i in range(3):p=e.lerp(H,.1+.33*i);b.cone(p+nn*.1,p+nn*.3-w*.08,.05,.004,IV,seg=8)
    for q in(-1,1):b.path([S.lerp(e,.3)+sd*q*.13+V((0,-.08,0)),e+sd*q*.14+V((0,-.08,.02)),e.lerp(H,.6)+sd*q*.16+V((0,-.06,0)),H+sd*q*.15],.016,.01,GL)
    b.ball(H+w*.1-nn*.02+V((0,-.14,.03)),(.055,.04,.055),GL)
    for i,o in enumerate((-.135,-.045,.045,.135)):
        a0=H+w*.16+sd*o;a1=a0+w*.17+sd*o*.55+nn*.07;a2=a1+w*.15+sd*o*.2-nn*.05;b.limb(a0,a1,.062,.055,FL);b.limb(a1,a2,.055,.042,FD);b.ball(a1,.06,FL);b.cone(a2-w*.02,a2+w*.16-nn*.12,.045,.003,IV,seg=10)
    t0=H+w*.02-sd*.18;t1=t0+w*.14-sd*.1-nn*.03;b.limb(t0,t1,.06,.05,FL);b.cone(t1,t1+w*.14+sd*.03-nn*.08,.045,.003,IV,seg=10)
NL=[0]
def headx(b,cls,sp,P,h,hair,C,tr,skin):
    hh=M0(HR[sp],0,.71);hh.pass_index=3;back=lambda v:v.z>-.45 and(v.y>-.25 or v.z>.52);fur=sp in('drake','giant','cat')
    if fur:
        if sp=='drake':[b.cone(h+V((0,-.12+.14*i,.4-.05*i*i*.35)),h+V((0,.0+.15*i,.6-.05*i*i*.35)),.08,0,hh,seg=6) for i in range(5)]
        if sp=='giant' and cls!='barbarian':b.ball(h+V((0,.1,.36)),(.16,.2,.1),hh)
        if sp=='giant' and cls=='barbarian':b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hh)
        if sp=='cat':b.ball(h+V((0,-.16,.36)),(.13,.14,.07),hh)
    else:
        b.shell(h,.405 if cls in('knight','rogue','wizard','cleric','bard') else .425,hh,back)
        if cls not in('knight','rogue','wizard','cleric'):
            if sp in('elf','ember') or cls=='paladin':b.ball(h+V((0,.24,-.28)),(.32,.17,.42),hair)
        if sp in('halfling','human'):
            for i in range(9):a=i*.7;b.ball(h+V((.27*math.cos(a),.06+.25*math.sin(a),.34 if cls not in('knight','rogue') else .3)),.12,hh)
        if (sp=='orc' or cls=='barbarian') and cls not in('knight','rogue','cleric','wizard'):b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hh)
    if cls=='barbarian':
        for x in(-1,1):b.box(h+V((x*.2,-.345,-.07)),(.16,.04,.035),M('#2f6fd0',0,.6),rot=(0,x*.3,x*.5),bev=.01)
        if sp in('human','orc','halfling'):b.ball(h+V((0,-.2,-.27)),(.27,.18,.16),hair)
    if cls=='rogue':b.tor(h+V((0,0,-.33)),.3,.11,M('#b02c44',0,.9),sc=(1,1,.9));b.path([(0.1,.3,1.2),(.16,.55,1.15),(.2,.8+P['lean'],1.02)],.1,.06,M('#b02c44',0,.9))
    if cls=='warlock':pact(b,P,C,tr)
    if cls=='monk':
        b.limb((-.27,-.16,1.12),(.24,-.26,.74),.05,.05,M('#b3261e',0,.8))
        for i in range(9):a=-.2+i*.43;b.ball((.27*math.cos(a-1.57+1.4),.02-.27*math.sin(a),1.2-.05*math.sin(a)),.05,M('#5a2f1b'))
    if cls=='sorcerer':
        for x in(-1,1):b.cone((x*.24,.06,1.14),(x*.44,.16,1.5),.15,.02,C,seg=10);b.tor((x*.3,.02,1.1),.15,.025,GOLD())
    if cls=='artificer':b.box((0,-.26,.7),(.42,.08,.5),M('#5a3a22',0,.8),rot=(-.08,0,0));b.cone((.0,.3,.7),(0,.34,1.25),.2,.2,GOLD());b.cone((0,.34,1.25),(.0,.36,1.42),.07,.05,DARK());b.ball((0,.36,1.46),.07,M('#7de8ff',0,.2,3))
    if cls=='druid':
        for i in range(12):
            if NL[0] and i in(8,9,10):continue
            a=i*math.pi/6;b.cone((.3*math.cos(a),.24*math.sin(a),1.2),(.52*math.cos(a),.44*math.sin(a),.98),.13,.01,M(['#6da043','#8bb84f','#c99a3b'][i%3],0,.8),seg=6)
s=BD.src;i=s.index("    # hair / headgear");j=s.index("    arms(b,cls,wpn,P,R,L,D)");s=s[:i]+"    headx(b,cls,sp,P,h,hair,C,tr,skin)\n"+s[j:]
i=s.index("    if cls in('paladin','knight','ranger','bard','warden'):\n");j=s.index("    # arms",i);s=s[:i]+s[j:]
G['headx']=headx;_k='.36,.3,C)';assert s.count(_k)==1;s=s.replace(_k,".36,.3,M('#1b1820',0,.75) if cls=='warlock' else C)")
exec(s,G)
_o=BD.Image.fromarray
if __name__=='__main__':
    # material numbers: 1 cloth, 2 metal, 3 hair that a helmet hides
    import numpy as np
    real=np.clip
    O=os.environ.get('OD','/tmp/d');os.makedirs(O,exist_ok=True);tag=sys.argv[1].replace(',','');exr(0,9);t=f'/tmp/x_d{os.getpid()}.exr';KK=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(20);SS=sys.argv[3].split(',') if len(sys.argv)>3 else SPS
    for c in sys.argv[1].split(','):
        for s_ in SS:
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(frames(c,w)):
                    if k not in KK:continue
                    o=f'{O}/{c}_{s_}_{j}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();body(c,s_,P,w);shoot(o,t,z0of(P))
    print('ALLDONE')
