"""Armor shapes: two more silhouettes for every class, worn over the body. Cloth and metal are marked so the game can dye them."""
import sys;Q=sys.argv[1:];sys.argv=['x'];from gear import *
def mats():
    C=M0('#b8b8bc',0,.85);C.pass_index=1;D=M0('#86868c',0,.9);D.pass_index=1;S=M0('#b9c2cf',.8,.32);S.pass_index=2;T=M0('#c9a24a',.8,.32);L=M0('#6b4428',0,.8);return C,D,S,T,L
def cut(cls,P,n):
    b=rig(P);C,D,S,T,L=mats();cs,sn=math.cos,math.sin
    def tabard(w,lo,both=True,trim=True):
        for q in((-1,1) if both else(-1,)):
            b.sheet([[(x*w,q*(.31+.02*abs(x)),1.02) for x in(-.5,0,.5)],[(x*w*1.05,q*.36,.72) for x in(-.5,0,.5)],[(x*w*1.15,q*.4,(.72+lo)/2) for x in(-.5,0,.5)],[(x*w*1.25,q*.43,lo+.05*abs(x)) for x in(-.5,0,.5)]],C,.03)
            if trim:b.path([(-w*.62,q*.45,lo+.03),(0,q*.45,lo),(w*.62,q*.45,lo+.03)],.022,.022,T)
    def mantle(r0,z0,r1,z1,m=None,rag=0,k=18):
        b.cone((0,.01,z0),(0,.01,z1),r0,r1,m or C,28)
        for i in range(k):
            a=i*math.tau/k;h=.1+(.07*((i*7)%3) if rag else 0);b.cone((r0*.97*cs(a),r0*.97*sn(a),z0+.03),(r0*1.04*cs(a),r0*1.04*sn(a),z0-h),r0*math.pi/k*1.1,.01,(m or C) if i%2 or not rag else D,seg=5)
    def collar(h,r=.3,m=None,n_=9,a0=.25,a1=2.9):
        for i in range(n_):a=a0+(a1-a0)*i/(n_-1);p=V((r*cs(a),r*.9*sn(a),1.16));b.box(p+V((.07*cs(a),.07*sn(a),h/2)),(.14,.03,h),m or C,rot=(-.22*sn(a),.22*cs(a),a+1.57),bev=.02)
    def skirt(lo,k=14,rag=0,m=None,a0=0,a1=math.tau):
        for i in range(k):
            a=a0+(a1-a0)*(i+.5)/k;l=lo+(.09*((i*5)%3) if rag else 0);p,q=V((.35*cs(a),.31*sn(a),.72)),V((.5*cs(a),.46*sn(a),l));b.box((p+q)/2,(abs(a1-a0)*.5/k*1.22,.03,(p-q).length+.03),[m or C,D][i%2] ,rot=(.2*sn(a)*1.6,-.2*cs(a)*1.6,a+1.57),bev=.015)
    def belt(z=.71,m=None):b.tor((0,0,z),.345,.05,m or L,sc=(1,.92,1));b.box((0,-.35,z),(.13,.05,.12),T,bev=.02)
    def pauld(s,r,m=None,lay=1,up=0):
        m=m or S
        for i in range(lay):p=V((s*(.42+.06*i),0,1.2-.11*i+up));b.ball(p,(r-.02*i,r*.95-.02*i,r*.62),m,(0,s*.35,0));b.tor(p+V((s*.02,0,-.05)),r-.02*i,.022,T,(0,s*.35,0))
    def scarf(long=.6,side=1):b.tor((0,0,1.2),.26,.08,C,sc=(1,.92,1));b.path([(side*.1,.26,1.18),(side*.2,.42,1.0),(side*.24,.5,1.18-long)],.08,.05,C);b.path([(side*.02,.26,1.16),(side*.02,.46,.96),(side*-.04,.52,1.2-long*.8)],.07,.045,D)
    def strap(s=1,m=None):b.limb((-s*.3,-.16,1.16),(s*.27,-.28,.74),.045,.045,m or L)
    def pouch(x,z=.63):a=math.atan2(-.3,x);b.box((x,-.3 if abs(x)<.3 else -.16,z),(.15,.11,.17),L,rot=(0,0,x*1.4),bev=.035);b.ball((x,-.37 if abs(x)<.3 else -.23,z+.02),.025,T)
    def sash(side=1,lo=.25):b.tor((0,0,.72),.35,.06,C,sc=(1,.92,1));b.path([(side*.22,-.27,.72),(side*.28,-.36,.5),(side*.27,-.36,lo)],.07,.06,C);b.path([(side*.3,-.22,.72),(side*.38,-.27,.52),(side*.4,-.25,lo+.1)],.055,.05,D)
    def disc(z,r):b.cone((0,-.31,z),(0,-.35,z),r,r,T,seg=24);[b.cone((r*cs(i*.785),-.34,z+r*sn(i*.785)),(r*1.7*cs(i*.785),-.34,z+r*1.7*sn(i*.785)),r*.28,.004,T,seg=6) for i in range(8)]
    k=(cls,n)
    if k==('knight',1):tabard(.4,.24);mantle(.36,1.04,.24,1.2,S,0,10);belt();b.cone((0,.02,1.12),(0,.02,1.3),.3,.27,S,20);disc(.97,.07)
    elif k==('knight',2):
        for s in(-1,1):pauld(s,.3,None,3,.03);b.box((s*.23,-.24,.5),(.25,.07,.34),S,rot=(-.2,0,s*.4),bev=.04);b.box((s*.36,.1,.5),(.07,.28,.34),S,rot=(0,-s*.25,0),bev=.04);b.cone((s*.5,0,1.36),(s*.62,0,1.64),.08,.01,S,seg=6)
        b.cone((0,.02,1.1),(0,.04,1.34),.33,.31,S,20);b.tor((0,.04,1.34),.31,.03,T);belt(.71,S)
    elif k==('paladin',1):tabard(.46,.16);disc(.94,.1);mantle(.5,1.0,.25,1.22,C,0,16);belt()
    elif k==('paladin',2):
        for s in(-1,1):
            pauld(s,.25,None,1)
            for i in range(5):b.path([(s*.45,.06+.04*i,1.2),(s*(.62+.05*i),.14+.05*i,1.42-.02*i),(s*(.72+.07*i),.24+.05*i,1.66-.11*i)],.075,.02,[S,T][i%2])
        skirt(.36,10,0,S);disc(1.0,.09);belt()
    elif k==('cleric',1):scarf(.7,1);strap(1);b.box((.36,-.06,.56),(.12,.26,.26),L,rot=(0,0,.2),bev=.05);belt();b.limb((.32,.2,.9),(-.36,.24,.94),.11,.11,D);[b.tor((x,.22,.92),.115,.02,L,(0,1.57,0)) for x in(-.22,.18)]
    elif k==('cleric',2):
        mantle(.55,.95,.26,1.22,C,0,20);b.tor((0,0,.96),.55,.03,T);collar(.3,.28,D,9)
        for s in(-1,1):b.sheet([[(s*.1,-.33,1.08),(s*.22,-.33,1.08)],[(s*.1,-.43,.7),(s*.23,-.43,.7)],[(s*.11,-.5,.3),(s*.25,-.48,.3)]],D,.03);b.box((s*.18,-.5,.33),(.15,.03,.05),T,bev=.01)
    elif k==('druid',1):
        W=M0('#8a6a44',0,.9)
        for s in(-1,1):
            b.path([(s*.36,.05,1.18),(s*.56,.1,1.42),(s*.6,.08,1.68)],.06,.02,W)
            for q,w in(((s*.54,.1,1.38),(s*.76,.04,1.5)),((s*.58,.1,1.5),(s*.46,.12,1.68)),((s*.59,.09,1.56),(s*.76,.1,1.72))):b.limb(q,w,.03,.008,W)
        for i in range(18):a=i*math.tau/18;r=.46 if i%2 else .4;b.ball((r*cs(a),r*sn(a),1.08 if i%2 else 1.15),(.13,.09,.05),C if i%3 else D,(.3*sn(a),-.5*cs(a),a))
        belt()
    elif k==('druid',2):
        mantle(.44,1.02,.25,1.2,C,1,14);b.tor((0,0,.72),.36,.06,D,sc=(1,.92,1))
        for i in range(13):a=i*math.tau/13;l=.26+.1*((i*5)%3);b.path([(.36*cs(a),.33*sn(a),.72),(.45*cs(a),.41*sn(a),.52),(.5*cs(a+.1),.46*sn(a+.1),l)],.035,.018,C);b.ball((.5*cs(a+.1),.46*sn(a+.1),l),(.06,.03,.07),D)
    elif k==('barbarian',1):
        F=D
        for i in range(34):a=i*math.tau/17;r=.34 if i<17 else .24;z=1.14 if i<17 else 1.24;b.cone((r*cs(a),r*sn(a),z+.03),(r*1.65*cs(a),r*1.6*sn(a),z-.16),.12,.015,C if i%2 else F,seg=5)
        belt(.7);b.ball((0,-.33,1.08),(.09,.06,.1),M0('#e8dcc0',0,.6))
        for s in(-1,1):b.cone((s*.05,-.36,1.13),(s*.2,-.4,1.24),.03,.005,M0('#e8dcc0',0,.6),seg=8)
    elif k==('barbarian',2):
        BO=M0('#e8dcc0',0,.6)
        for s in(-1,1):
            for i in range(4):b.path([(0,-.33,1.08-.1*i),(s*.2,-.31,1.1-.1*i),(s*.33,-.14,1.05-.1*i)],.034,.02,BO)
            b.ball((s*.44,0,1.2),(.2,.2,.14),L);[b.cone((s*(.4+.07*i),-.06,1.28-.03*i),(s*(.46+.14*i),-.1,1.56-.09*i),.05,.004,BO,seg=8) for i in range(3)]
        skirt(.34,10,1,C);belt(.72)
    elif k==('rogue',1):
        collar(.26,.29,C,9,.2,2.95);skirt(.2,9,0,C,.35,2.8);strap(1);belt();[b.ball((0,-.33,.98-.1*i),.022,T) for i in range(3)]
        for s in(-1,1):b.ball((s*.42,0,1.17),(.17,.18,.1),C,(0,s*.3,0))
    elif k==('rogue',2):
        scarf(.95,-1);strap(1);strap(-1);belt()
        for i in range(4):b.box((-.2+.12*i,-.25-.02*i,1.06-.09*i),(.05,.05,.15),S,rot=(0,.9,0),bev=.01)
        pouch(.24);pouch(-.24)
    elif k==('ranger',1):
        mantle(.5,.9,.28,1.2,C,1,14);b.ball((0,.22,1.2),(.28,.2,.17),D);b.tor((0,.03,1.2),.28,.06,D,sc=(1,.95,1));b.ball((.04,-.31,1.16),(.05,.03,.05),T);belt()
    elif k==('ranger',2):
        skirt(.36,11,0,C);strap(-1);belt();pouch(.22);b.ball((-.42,0,1.18),(.21,.21,.14),L,(0,-.3,0));b.tor((-.43,0,1.13),.2,.02,T,(0,-.3,0))
        for i in range(4):b.cone((.18+.05*i,.3,1.1),(.24+.06*i,.34,1.56),.02,.02,L,seg=6);b.cone((.235+.06*i,.335,1.48),(.25+.06*i,.345,1.64),.05,.005,[C,D][i%2],seg=4)
        b.cone((.1,.28,.62),(.28,.32,1.16),.12,.14,L,16)
    elif k==('wizard',1):
        for s in(-1,1):b.sheet([[(s*.2,-.2,1.2),(s*.24,0,1.26),(s*.2,.2,1.2)],[(s*.5,-.2,1.12),(s*.56,0,1.2),(s*.5,.2,1.12)],[(s*.8,-.08,1.14),(s*.84,0,1.24),(s*.8,.08,1.14)]],C,.05);b.ico((s*.86,0,1.18),.05,T)
        b.tor((0,0,1.18),.26,.06,D,sc=(1,.92,1));sash(1,.3)
        for i,(x,z) in enumerate(((-.12,.96),(.1,.86),(-.02,1.06))):b.ico((x,-.33,z),.035,T)
    elif k==('wizard',2):
        b.sheet([[(-.3,.16,1.2),(0,.3,1.2),(.4,.1,1.2)],[(-.36,.34,.9),(.05,.46,.9),(.56,.2,.94)],[(-.34,.44,.5),(.06,.56,.46),(.62,.3,.56)]],C,.03);b.tor((0,0,1.19),.25,.05,D,sc=(1,.92,1));belt()
        b.box((.33,-.14,.56),(.1,.22,.26),D,rot=(0,0,-.3),bev=.02);b.box((.345,-.15,.56),(.1,.18,.22),M0('#f0e6cc',0,.9),rot=(0,0,-.3),bev=.005);pouch(-.22)
        for i in range(3):b.cone((-.3+.02*i,-.2+.1*i,.52),(-.3+.02*i,-.2+.1*i,.66),.035,.035,M0(['#7fd0ff','#ff9ad0','#a8f08a'][i],0,.2,1),seg=10)
    elif k==('warlock',1):
        collar(.5,.3,C,11,.1,3.04);b.tor((0,0,1.14),.31,.035,T,sc=(1,.92,1));skirt(.2,12,1,D,.4,2.74)
        for s in(-1,1):b.cone((s*.4,0,1.2),(s*.62,.04,1.4),.12,.006,C,seg=6)
    elif k==('warlock',2):
        skirt(.22,14,1,C);belt(.72,S);I=S
        for s in(-1,1):
            for i in range(9):t=i/8;b.tor((s*(.36-.66*t),-.2-.16*sn(t*3.14),1.14-.36*t),.035,.012,I,(1.57*(i%2),.8,0))
        for s in(-1,1):b.ball((s*.42,0,1.18),(.18,.18,.12),D);b.cone((s*.46,0,1.24),(s*.5,0,1.46),.05,.004,I,seg=6)
    elif k==('bard',1):
        for i in range(18):a=i*math.tau/18;b.ball((.32*cs(a),.3*sn(a),1.2+.02*(i%2)),(.1,.05,.05),M0('#f4efe4',0,.9),(0,0,a))
        for s in(-1,1):
            b.ball((s*.44,0,1.1),(.21,.21,.2),C);[b.box((s*(.44+.2*cs(a)),.2*sn(a),1.1),(.03,.05,.3),D,rot=(0,0,a),bev=.01) for a in(0,1.1,2.1,3.2,4.2,5.3)]
        sash(-1,.28)
    elif k==('bard',2):collar(.2,.28,D,9,.2,2.95);skirt(.18,11,0,C,.2,2.94);belt();[b.ball((x,-.33,z),.024,T) for x in(-.1,.1) for z in(.84,.95,1.06)];b.sheet([[(-.3,-.16,1.18),(-.08,-.32,1.1)],[(-.28,-.24,.96),(-.04,-.34,.94)],[(-.3,-.24,.76),(-.1,-.34,.74)]],D,.025);b.sheet([[(.3,-.16,1.18),(.08,-.32,1.1)],[(.28,-.24,.96),(.04,-.34,.94)],[(.3,-.24,.76),(.1,-.34,.74)]],D,.025)
    elif k==('monk',1):sash(1,.14);b.sheet([[(-.36,-.06,1.2),(-.1,-.3,1.16)],[(-.18,-.28,.98),(.08,-.34,.96)],[(.1,-.32,.76),(.32,-.2,.76)]],C,.04);b.sheet([[(-.36,.06,1.2),(-.1,.3,1.16)],[(-.18,.28,.98),(.08,.34,.96)],[(.1,.32,.76),(.32,.2,.76)]],C,.04);b.ball((-.4,0,1.17),(.17,.2,.1),C,(0,-.3,0))
    elif k==('monk',2):
        for i in range(16):a=i*math.tau/16;b.ball((.3*cs(a),-.06+.3*sn(a),1.14-.1*(1-sn(a))*.9),.052,M0('#8a4a2a',0,.4))
        skirt(.24,12,0,C);b.tor((0,0,.72),.36,.065,D,sc=(1,.92,1));b.ball((0,-.36,.84),.075,T)
    elif k==('sorcerer',1):
        for s in(-1,1):[b.cone((s*.34,-.1+.1*i,1.18),(s*(.66+.05*i),-.14+.16*i,1.5-.12*i),.12,.006,[C,D][i%2],seg=6) for i in range(3)]
        b.tor((0,0,1.17),.28,.05,T,sc=(1,.92,1));skirt(.26,12,1,C)
    elif k==('sorcerer',2):
        for q in range(2):b.path([((.5+.08*q)*cs(a),(.48+.08*q)*sn(a),.5+.11*i+.25*q) for i,a in enumerate([q*3+j*.9 for j in range(6)])],.055,.03,[C,D][q])
        b.ico((0,-.34,1.02),.07,M0('#ff9ad0',0,.2,3));b.tor((0,-.33,1.02),.1,.02,T,(1.57,0,0));b.tor((0,0,.72),.35,.05,D,sc=(1,.92,1))
    elif k==('artificer',1):
        b.sheet([[(-.2,-.32,1.08),(.2,-.32,1.08)],[(-.28,-.36,.78),(.28,-.36,.78)],[(-.33,-.42,.5),(.33,-.42,.5)],[(-.32,-.47,.24),(.32,-.47,.24)]],C,.04);belt();[b.limb((s*.18,-.3,1.08),(s*.22,.14,1.2),.03,.03,L) for s in(-1,1)];pouch(.26,.6);b.box((-.2,-.45,.46),(.2,.05,.16),D,bev=.02)
        for i in range(3):b.cone((-.26+.06*i,-.47,.5),(-.26+.06*i,-.47,.66),.018,.024,S,seg=8)
    elif k==('artificer',2):
        b.cone((-.16,.4,.72),(-.16,.4,1.22),.15,.15,T,20);b.cone((.17,.4,.72),(.17,.4,1.22),.15,.15,S,20);[b.ball((x,.4,1.22),(.15,.15,.09),T) for x in(-.16,.17)];[b.cone((x,.42,1.28),(x*1.3,.46,1.6),.045,.06,S,12) for x in(-.16,.17)]
        for s in(-1,1):b.limb((s*.28,-.2,1.16),(s*.26,-.27,.76),.04,.04,L);b.path([(s*.2,.36,.86),(s*.44,.16,.82),(s*.36,-.14,.78)],.035,.035,T)
        b.cone((0,-.31,.96),(0,-.37,.96),.1,.1,T,20);b.ball((0,-.37,.96),(.07,.02,.07),M0('#8fe6ff',0,.2,2));belt()
    elif k==('warden',1):
        W=M0('#6f4e32',0,.95);W2_=M0('#8a6442',0,.95)
        for s in(-1,1):
            for i in range(4):b.box((s*(.42+.05*i),-.02,1.27-.1*i),(.3-.02*i,.42-.03*i,.07),[W,W2_][i%2],rot=(0,s*(.35+.1*i),0),bev=.03)
            b.path([(s*.46,0,1.28),(s*.62,.04,1.46),(s*.58,.02,1.62)],.05,.012,W);b.ball((s*.6,.02,1.6),(.09,.05,.07),C)
        skirt(.36,9,0,C);belt(.72)
    elif k==('warden',2):
        mantle(.52,.98,.27,1.22,C,1,16)
        for i in range(9):a=i*.7;b.ball((.44*cs(a),.44*sn(a),1.1),(.07,.07,.035),[M0('#f2b6d8',0,.7),M0('#ffe08a',0,.7),D][i%3])
        tabard(.34,.28,True,False);belt(.72)
    return b
if __name__=='__main__':
    O='/tmp/cut';os.makedirs(O,exist_ok=True);exr(0,7);tx=f'/tmp/x_c{os.getpid()}.exr';KK=[int(x) for x in Q[1].split(',')] if len(Q)>1 else range(20);JJ=[int(x) for x in Q[2].split(',')] if len(Q)>2 else (0,1)
    for c in Q[0].split(','):
        for j,w in enumerate(WP[c]):
            if j not in JJ:continue
            for k,P in enumerate(frames(c,w)):
                if k not in KK:continue
                for n in(1,2):
                    o=f'{O}/{c}_{j}_{n}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();cut(c,P,n);shoot(o,tx,z0of(P))
    print('CUTOK')
