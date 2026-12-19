"""Two new places and the things boss fights are built around."""
import sys;sys.argv,AV=[sys.argv[0]],sys.argv[1:]
exec(open('mon3.py').read().split("if __name__=='__main__'")[0])
BR=lambda:M('#c88a3a',.9,.3);CU=lambda:M('#a85a34',.85,.4);IR=lambda:M('#4a4d58',.85,.45)
def gear(b,c,r,n,m,ax=(0,1,0),t=.09,ph=0):
    c=V(c);q=V(ax).to_track_quat('Z','Y');a=V(ax).normalized();b.cone(c-a*t/2,c+a*t/2,r,r,m,24)
    for i in range(n):w=ph+i*math.tau/n;d=q@V((math.cos(w),math.sin(w),0));b.cone(c+d*r*.9,c+d*r*1.24,t*.75,t*.5,m,seg=6)
    b.cone(c-a*t*.8,c+a*t*.8,r*.35,r*.35,IR(),16)
def feathers(b,h,n,r,l,m,back=0):
    for i in range(n):a=i*2.4;b.cone(h+V((r*math.cos(a),r*.8*math.sin(a),-.05+.03*(i%4))),h+V((r*1.35*math.cos(a),r*1.1*math.sin(a)+back,-.05-l)),.07,.005,m,seg=6)
def birdw(b,c1,c2,span,z,y,f):
    for s in(-1,1):
        A=V((s*.2,y,z));E=A+V((s*span*.55,.15,span*.42+f));T=E+V((s*span*.75,.12,span*.1+f*1.4));b.limb(A,E,.1,.08,c1);b.limb(E,T,.08,.04,c1)
        for i in range(11):
            q=i/10;p=(A.lerp(E,q*2) if q<.5 else E.lerp(T,q*2-1));L=span*(.5+.28*math.sin(q*2.6));e=p+V((s*(.1+.42*q)*span*.7,.1+.04*i%2,-L*(1-.35*q)));b.cone(p,e,.12*span,.02,c2 if i%3 else c1,seg=8)
def talon(b,x,y,z,m,s=1):
    for i in(-1,0,1):b.cone((x,y,z),(x+i*.1*s,y-.2*s,z-.07*s),.04*s,.005,m,seg=6)
def harpy(b,pose):
    b.root.location=(0,0,.22+{'walkA':.1,'walkB':-.06,'wind':.16}.get(pose,0));S=M('#d9a58a',0,.6);F=M('#6a4f8a',0,.85);F2=M('#b89ad8',0,.85);hit=pose in('hit','rec');piv(b,PV(pose,.35));b.ball((0,0,.95),(.24,.21,.3),S);b.ball((0,.02,.78),(.27,.24,.24),F);feathers(b,V((0,0,.72)),14,.2,.22,F2);h=V((0,-.05,1.45));b.ball(h,(.31,.3,.31),S);eyes(b,h,.3,'#ffe14a',.13,.07,3)
    b.cone(h+V((0,-.27,-.05)),h+V((0,-.45,-.13)),.07,.005,M('#e8a03a'),seg=8)
    for i in range(16):a=i*.4-.1;b.cone(h+V((.24*math.cos(a),.05+.22*abs(math.sin(a)),.12)),h+V((.5*math.cos(a),.3+.35*abs(math.sin(a)),.42-.06*(i%4))),.1,.005,F if i%2 else F2,seg=6)
    birdw(b,F,F2,.68,1.08,.1,FL(pose)*.7);m=M('#e8a03a',0,.5)
    for s in(-1,1):y=-.45 if hit else .1;b.limb((s*.13,0,.68),(s*.16,y*.6,.38),.07,.05,F);b.limb((s*.16,y*.6,.38),(s*.17,y,.2),.045,.04,m);talon(b,s*.17,y,.2,m,1.2)
def stormling(b,pose):
    z={'walkA':.07,'walkB':-.05,'wind':.12}.get(pose,0);b.root.location=(0,0,.15+z);C=M('#5f6f9a',0,.95);C2=M('#8fa2cc',0,.95);Z=M('#ffe86a',0,.2,9);hit=pose in('hit','rec');h=V((0,-.05-.12*hit,1.1));random.seed(6)
    for i in range(15):a=i*2.4;r=.32+.05*(i%3);b.ball(h+V((r*math.cos(a),.75*r*math.sin(a),.16*math.sin(i*1.7)+.02)),(.22,.2,.19),C if i%3 else C2)
    b.ball(h,(.36,.32,.3),C);eyes(b,h+V((0,-.14,0)),.33,'#fff6a8',.15,.08,10);b.box(h+V((0,-.42,-.16)),(.2,.05,.05),M('#1c2138'),bev=.02)
    for k,x in enumerate((-.18,.12)):
        p=[h+V((x,0,-.25))];
        for j in range(4):p.append(p[-1]+V(((-1)**(j+k)*.13,0,-.17)))
        b.path(p,.045,.015,Z)
    for s in(-1,1):
        H=V((s*(.62 if not hit else .4),-.15-.5*hit,1.05+.25*(pose=='wind')));b.limb(h+V((s*.3,0,-.05)),H,.1,.09,C2);b.ico(H,.12 if pose!='wind' else .18,Z)
def sparklet(b,pose):stormling(b,pose)
def griffon(b,pose):
    S=M('#b5813f',0,.8);W=M('#f1e6cf',0,.8);K=M('#7a4f24',0,.85);Y=M('#f0b030',0,.5);hit=pose in('hit','rec');piv(b,0);b.ball((0,.42,.74),(.34,.58,.34),S);b.ball((0,-.08,.86),(.36,.36,.4),W);feathers(b,V((0,-.1,.86)),16,.3,.2,W)
    for s in(-1,1):
        f=QF(pose,-.5 if s<0 else -.2,s,-1) if pose!='wind' else -.15;b.limb((s*.22,-.12,.66),(s*.24,f,.1),.1,.07,W);talon(b,s*.24,f,.1,Y,1.3);r=QF(pose,.1,s,1);b.limb((s*.24,.7,.62),(s*.26,.75+r,.12),.16,.08,S);b.ball((s*.26,.68+r,.09),(.11,.16,.09),S)
    h=V((0,-.38-.12*hit,1.34+.1*(pose=='wind')));b.limb((0,-.1,.95),h,.26,.22,W);b.ball(h,(.27,.29,.27),W);b.cone(h+V((0,-.2,-.02)),h+V((0,-.5,-.1)),.14,.02,Y);b.cone(h+V((0,-.42,-.06)),h+V((0,-.5,-.2)),.05,.005,Y,seg=8);eyes(b,h,.27,'#1c1410',.14,.055,0,.06,-.75)
    for s in(-1,1):b.cone(h+V((s*.14,.05,.18)),h+V((s*.22,.16,.46)),.08,.005,K,seg=8)
    b.path([(0,.95,.75),(0,1.25,.6),(.1,1.45,.85),(.05,1.5,1.05)],.06,.04,S);b.ball((.05,1.5,1.1),(.1,.1,.14),K);birdw(b,K,S,.8,1.0,.2,FL(pose)*.6)
def roc(b,pose):
    b.root.scale=(1.36,)*3;N=M('#2f4a86',0,.75);N2=M('#6f9ae0',0,.75);W=M('#e8f0ff',0,.8);Y=M('#f2b62e',0,.45);Z=M('#fff08a',0,.2,9);hit=pose in('hit','rec');wind=pose=='wind'
    piv(b,PV(pose,.2));b.ball((0,.08,.95),(.46,.52,.5),N);b.ball((0,-.18,.92),(.36,.36,.42),W);feathers(b,V((0,-.1,1.12)),22,.34,.28,N2)
    for s in(-1,1):b.limb((s*.22,.05,.6),(s*.26,-.1,.3),.15,.1,N);b.limb((s*.26,-.1,.3),(s*.27,-.1-.1*hit,.1),.07,.06,Y);talon(b,s*.27,-.12-.1*hit,.1,Y,2)
    h=V((0,-.4-.3*hit,1.62+.16*wind-.2*hit));b.limb((0,-.05,1.2),h,.3,.24,N);feathers(b,h.lerp(V((0,-.05,1.2)),.5),14,.24,.22,N2);b.ball(h,(.3,.32,.29),W);b.cone(h+V((0,-.22,-.02)),h+V((0,-.62,-.1)),.17,.03,Y);b.cone(h+V((0,-.54,-.07)),h+V((0,-.63,-.27)),.07,.005,Y,seg=8)
    if hit or wind:b.cone(h+V((0,-.2,-.14)),h+V((0,-.48,-.3)),.1,.02,Y);b.ico(h+V((0,-.5,-.17)),.1 if wind else .16,Z)
    eyes(b,h,.3,'#fff08a',.17,.065,9,.07,-.72)
    for i in range(7):x=(i-3)*.085;b.cone(h+V((x,.05,.2)),h+V((x*2.1,.34,.62-.05*abs(i-3))),.075,.005,N if i%2 else Y,seg=7)
    for i in range(7):x=(i-3)*.14;b.cone((x*.6,.5,.85),(x*1.5,1.35,.62),.11,.04,N if i%2 else N2,seg=8)
    birdw(b,N,N2,1.1,1.26,.15,FL(pose)*.85+.04)
    for s,p in((-1,(-.95,.2,1.6)),(1,(.98,.2,1.5))):
        q=[V(p)]
        for j in range(4):q.append(q[-1]+V(((-1)**j*.1,0,-.16)))
        b.path(q,.032,.01,Z)
def gearling(b,pose):
    ph={'walkA':.4,'walkB':-.4,'wind':.2,'hit':.9,'rec':.6}.get(pose,0);z=.12*(pose=='hit');b.ball((0,0,.5+z),(.32,.32,.26),BR());b.tor((0,0,.5+z),.33,.05,CU());gear(b,(0,.02,.8+z),.17,8,CU(),(0,0,1),.06,ph);b.ball((0,-.27,.53+z),(.14,.1,.14),M('#59e0ff',0,.2,6));b.tor((0,-.29,.53+z),.15,.035,IR(),(math.pi/2,0,0))
    for i in range(6):
        a=i*math.tau/6+.5;s=.12*math.sin(ph*4+i*3.1) if pose!='idle' else 0;k=V((.5*math.cos(a),.5*math.sin(a),.58+z));b.limb((.25*math.cos(a),.25*math.sin(a),.46+z),k,.05,.04,IR());b.cone(k,(.64*math.cos(a+s),.64*math.sin(a+s),.02),.045,.01,CU(),seg=8)
def sentinel(b,pose):
    R,L,D=arms3(pose);m=BR();k=IR()
    for x,y in((-.2,LY(pose,0,-.2)),(.2,LY(pose,1,.15))):b.limb((x,0,.5),(x,y*.6-.04,.32),.1,.09,k);b.cone((x,y*.6-.04,.34),(x,y,.1),.11,.15,m);b.box((x,y-.06,.07),(.24,.36,.14),k)
    piv(b,PV(pose,.25));b.cone((0,0,.56),(0,0,1.16),.26,.4,m,20);b.tor((0,0,1.14),.39,.05,CU());b.tor((0,0,.6),.28,.05,CU());gear(b,(0,-.36,.9),.15,9,CU(),(0,1,.1),.07,.3*(pose=='wind'));b.ball((0,-.4,.9),.07,M('#59e0ff',0,.2,7))
    for s,H in((V((-.45,0,1.1)),R),(V((.45,0,1.1)),L)):e=(s+H)/2+V((.1*(1 if s.x>0 else -1),.05,-.1));b.ball(s,.18,k);b.limb(s,e,.08,.07,k);b.ball(e,.1,CU());b.limb(e,H,.1,.11,m);b.ball(H,.12,k)
    h=V((0,-.03,1.42));b.cone(h+V((0,0,-.22)),h+V((0,0,.16)),.25,.27,m,20);b.ball(h+V((0,0,.16)),(.27,.27,.16),m);b.box(h+V((0,-.24,.02)),(.36,.08,.1),M('#59e0ff',0,.3,7),bev=.02);b.cone(h+V((0,0,.3)),h+V((0,0,.5)),.05,.02,CU())
    D=D.normalized();b.limb(R-D*.3,R+D*.95,.045,.045,k);p=R+D*.85;b.box(p,(.2,.34,.28),CU(),bev=.04);b.box(L+V((0,-.16,0)),(.6,.08,.75),m,bev=.06);gear(b,L+V((0,-.22,0)),.16,8,CU(),(0,1,0),.05)
def walker(b,pose):
    z={'walkA':.05,'walkB':-.03}.get(pose,0);k=IR();ks=.14*(pose=='hit');b.root.location=(0,.0,z)
    for i in range(4):sx=-1 if i%2 else 1;sy=-1 if i<2 else 1;q=QF(pose,0,sx,sy)*.6 if pose[:4]=='walk' else 0;kn=V((sx*.48,sy*.36,.62));b.limb((sx*.18,sy*.12,.62),kn,.07,.06,k);b.cone(kn,(sx*.56,sy*.46+q,.02),.07,.03,BR(),seg=8)
    b.ball((0,0,.66),(.28,.3,.2),BR());b.cone((0,0,.75),(0,0,.9),.12,.12,CU());f=V((0,-1,.03)).normalized();c=V((0,.1+ks,1.02));b.box(c+f*.1,(.16,.95,.14),M('#7a4a26',0,.8),bev=.03);t=c+f*.5;w=.16 if pose=='wind' else .04 if pose in('hit',) else .1
    P=[t+V((x*.62,.5*w*4*abs(x)**1.5,0)) for x in(-1,-.6,-.25,0,.25,.6,1)];b.path(P,.05,.05,STEEL());n=c+V((0,.28 if pose!='hit' else -.3,.1))
    for e in(P[0],P[-1]):b.cone(e,n,.014,.014,M('#fff3d8',0,.5,.4))
    if pose!='hit':b.cone(n,n+f*.95,.035,.035,M('#e8d3a0'));b.cone(n+f*.95,n+f*1.2,.08,0,STEEL(),seg=8)
    b.ball(c+V((0,-.1,.2)),(.1,.1,.09),M('#59e0ff',0,.2,6));gear(b,(.3,.12+ks,.95),.14,8,CU(),(1,0,0),.06,.5*(pose=='wind'))
def boiler(b,pose):
    w=pose=='wind';s=1.14 if w else 1;R_,L,D=arms3(pose);k=IR()
    for x,y in((-.2,LY(pose,0,-.12)),(.2,LY(pose,1,.1))):b.limb((x,0,.34),(x,y,.1),.08,.08,k);b.ball((x,y-.05,.08),(.13,.18,.09),k)
    piv(b,PV(pose,.15));b.ball((0,0,.78),(.46*s,.42*s,.5*s),CU());b.tor((0,0,.78),.46*s,.045,BR());b.tor((0,0,1.06),.37*s,.04,BR())
    for i in range(8):a=i*math.tau/8;b.ball((.47*s*math.cos(a),.44*s*math.sin(a),.78),.045,BR())
    b.ball((0,-.37*s,.72),(.2,.09,.2),M('#ff7a1e',0,.3,9 if w else 4));b.tor((0,-.4*s,.72),.21,.04,k,(math.pi/2,0,0))
    for x in(-.08,0,.08):b.cone((x,-.46*s,.56),(x,-.46*s,.88),.015,.015,k)
    b.cone((.12,.05,1.15),(.14,.06,1.55),.09,.11,k);b.cone((-.16,0,1.15),(-.16,0,1.35),.06,.08,k)
    for i in range(4 if w else 2):b.ball((.16+.05*i,.08,1.68+.13*i),.1+.03*i,M('#eef2f6',0,1,.3,.75))
    eyes(b,V((0,-.06,1.06)),.4*s,'#ffe14a',.13,.06,7)
    for q,H in((-1,R_),(1,L)):b.limb((q*.42*s,0,.9),H*.8+V((0,0,.1)),.06,.07,k);b.ball(H*.8+V((0,0,.1)),.1,BR())
def crusher(b,pose):
    b.root.scale=(1.12,)*3;R_,L,D=arms3(pose);k=IR();m=BR()
    for x,y in((-.3,LY(pose,0,-.18)),(.3,LY(pose,1,.14))):b.limb((x,0,.5),(x,y,.2),.16,.17,k);b.box((x,y-.05,.1),(.34,.44,.2),m)
    piv(b,PV(pose,.22));b.box((0,0,.92),(.86,.6,.66),m,bev=.12);b.box((0,-.31,.92),(.5,.06,.4),k,bev=.04)
    for i in range(4):b.box((0,-.345,.78+.09*i),(.4,.03,.04),M('#ff7a1e',0,.3,6),bev=.01)
    h=V((0,-.14,1.36));b.box(h,(.4,.36,.3),k,bev=.07);b.box(h+V((0,-.19,.02)),(.3,.05,.09),M('#ff9a3a',0,.3,8),bev=.02);gear(b,(0,.34,1.05),.3,11,CU(),(0,1,0),.1)
    for q,H in((-1,R_),(1,L)):
        s=V((q*.58,0,1.16));b.ball(s,.24,CU());H=V(H)+V((q*.08,0,-.02));b.limb(s,H,.12,.14,k);b.cone(H+V((0,0,-.2)),H+V((0,0,.2)),.27,.27,m,18);b.tor(H+V((0,0,.15)),.27,.04,CU());b.tor(H+V((0,0,-.15)),.27,.04,CU())
    for x in(-.28,.28):b.cone((x,.2,1.22),(x,.24,1.6),.08,.1,k)
def colossus(b,pose):
    b.root.scale=(1.34,)*3;R_,L,D=arms3(pose);k=IR();m=BR();hot=M('#ff8a2a',0,.2,12 if pose=='wind' else 7);hit=pose in('hit','rec')
    for x,y in((-.32,LY(pose,0,-.2)),(.32,LY(pose,1,.15))):b.limb((x*.8,0,.62),(x,y*.5-.05,.38),.14,.13,k);b.cone((x,y*.5-.05,.44),(x,y,.12),.16,.24,m,18);b.box((x,y-.06,.08),(.42,.52,.16),k,bev=.04);gear(b,(x+(.17 if x>0 else -.17),y*.5-.04,.42),.12,8,CU(),(1,0,0),.06)
    piv(b,PV(pose,.2));b.cone((0,0,.6),(0,0,1.3),.34,.58,m,28);b.ball((0,0,1.3),(.58,.46,.2),m);b.tor((0,0,.64),.37,.06,CU());b.tor((0,0,1.28),.57,.06,CU())
    b.ball((0,-.44,1.0),(.24,.12,.24),hot);b.tor((0,-.5,1.0),.25,.05,k,(math.pi/2-.1,0,0));gear(b,(0,-.5,1.0),.11,7,CU(),(0,1,.1),.05,.4*hit)
    for i in range(6):a=i*math.tau/6;b.cone((.1*math.cos(a),-.55,1.0+.1*math.sin(a)),(.24*math.cos(a),-.52,1.0+.24*math.sin(a)),.025,.02,k,seg=6)
    h=V((0,-.12,1.66));b.cone(h+V((0,0,-.2)),h+V((0,0,.14)),.23,.27,k,20);b.ball(h+V((0,0,.14)),(.28,.28,.2),m);b.box(h+V((0,-.25,.03)),(.4,.07,.09),hot,bev=.02)
    for i in range(7):a=i*math.tau/7;b.cone(h+V((.23*math.cos(a),.23*math.sin(a),.24)),h+V((.27*math.cos(a),.27*math.sin(a),.5)),.055,.0,GOLD(),seg=6)
    for q,H in((-1,R_),(1,L)):
        s=V((q*.72,0,1.34));b.ball(s,.27,m);b.tor(s,.27,.05,CU(),(0,math.pi/2,0));H=V(H)+V((q*.16,0,0));e=(s+H)/2+V((q*.12,.06,-.1));b.limb(s,e,.11,.1,k);b.ball(e,.14,CU());b.limb(e,H,.14,.18,m)
        if q<0:D_=D.normalized();b.limb(H-D_*.35,H+D_*1.0,.06,.06,k);c=H+D_*.95;b.cone(c-V((.3,0,0)),c+V((.3,0,0)),.26,.26,m,20);b.tor(c-V((.26,0,0)),.26,.04,CU(),(0,math.pi/2,0));b.tor(c+V((.26,0,0)),.26,.04,CU(),(0,math.pi/2,0))
        else:
            b.ball(H,.2,k)
            for i in(-1,0,1):b.limb(H+V((i*.12,-.1,0)),H+V((i*.15,-.34,-.06)),.06,.04,m)
    for x in(-.34,.34):
        b.cone((x,.32,1.3),(x*1.1,.38,1.95),.1,.13,k);b.tor((x*1.1,.38,1.95),.13,.03,CU())
        for i in range(3):b.ball((x*1.1+.04*i,.4,2.08+.15*i),.12+.04*i,M('#e8ecf2',0,1,.3,.7))
# ---- the things fights turn on
def egg(b,pose):
    p=pose in('wind','hit');random.seed(3);b.ball((0,0,.5),(.36,.34,.48),M('#b8a48c',0,.5,0 if not p else .25))
    for i in range(14):a=i*2.4;u=.1+.9*(i/14);b.ball((.35*math.cos(a)*math.sin(u*3),.33*math.sin(a)*math.sin(u*3),.5+.46*math.cos(u*3)),.05,M('#9a5ad0',0,.3,.8 if p else 0))
    for i in range(12):a=i*.55;b.limb((.22*math.cos(a),.22*math.sin(a),.3+.04*(i%3)),(.62*math.cos(a),.5*math.sin(a),.02),.025,.015,M('#f2f2f6',0,.5,.2))
def phyl(b,pose):
    p=pose in('wind','hit');G=M('#8dff5a',0,.2,9 if p else 5);K=M('#3a2c4a',0,.7);b.box((0,0,.12),(.6,.6,.24),K);b.cone((0,0,.24),(0,0,.56),.12,.2,K);b.ico((0,0,.98),(.2,.2,.32),G,smooth=False) if False else b.ico((0,0,.98),(.2,.2,.32),G)
    for i in range(4):a=i*math.pi/2+.78;b.path([(.22*math.cos(a),.22*math.sin(a),.56),(.34*math.cos(a),.34*math.sin(a),.95),(.2*math.cos(a),.2*math.sin(a),1.4)],.05,.02,GOLD())
    b.tor((0,0,.58),.24,.04,GOLD());b.tor((0,0,1.42),.13,.03,GOLD())
def iceblock(b,pose):
    I=M('#a8e0ff',.1,.08,.25,.55);b.ico((0,0,.72),(.52,.46,.78),I,(0,0,.3))
    for i in range(9):a=i*.72;b.cone((.36*math.cos(a),.34*math.sin(a),.02),(.62*math.cos(a),.55*math.sin(a),.5+.2*(i%3)),.15,0,M('#d9f4ff',0,.1,.2,.8),seg=5,smooth=False)
def tentacle(b,pose):
    S=M('#7a2a4a',0,.4);Y=M('#f0b0a0',0,.6);P={'idle':[(0,.1,0),(0,.15,.7),(.1,0,1.3),(0,-.3,1.65),(-.1,-.5,1.45)],'wind':[(0,.1,0),(0,.25,.8),(.1,.35,1.5),(0,.3,2.1),(-.05,.1,2.4)],'hit':[(0,.1,0),(0,.0,.7),(0,-.4,1.0),(0,-.9,.7),(0,-1.2,.2)],'rec':[(0,.1,0),(0,.1,.7),(0,-.2,1.2),(0,-.7,1.2),(0,-1.0,.8)]}.get(pose) or [(0,.1,0),(.1,.15,.7),(-.1,0,1.3),(.1 if pose=='walkA' else -.15,-.3,1.7),(0,-.5,1.5)]
    b.path(P,.26,.05,S);P=[V(p) for p in P]
    for i in range(4):
        for j in(.2,.7):p=P[i].lerp(P[i+1],j);b.ball(p+V((0,-.2+.035*(i*2+j*2),0)),.085-.012*i,Y)
    for i in range(9):a=i*.7;b.ball((.36*math.cos(a),.1+.3*math.sin(a),.02),(.16,.14,.07),M('#8fd0dc',0,.1))
def pyre(b,pose):
    p=pose in('wind','hit','walkA');K=DARK();b.cone((0,0,0),(0,0,.14),.36,.3,K);b.cone((0,0,.14),(0,0,.7),.1,.12,K);b.cone((0,0,.7),(0,0,.95),.2,.42,K);b.tor((0,0,.95),.41,.05,M('#8a2a1a',.6,.4))
    for i in range(7):a=i*.9;r=.2*(i>0);b.cone((r*math.cos(a),r*math.sin(a),.92),(r*.6*math.cos(a+p),r*.6*math.sin(a+p),1.35+.14*((i+p)%3)+(.3 if i==0 else 0)),.16,0,M('#ffd24a' if i==0 else '#ff6a1e',0,.4,7))
    for i in range(4):a=i*math.pi/2+.4;b.cone((.36*math.cos(a),.36*math.sin(a),.9),(.52*math.cos(a),.52*math.sin(a),1.2),.05,0,K,seg=6)
def rod(b,pose):
    p=pose in('wind','hit','walkA');k=IR();b.box((0,0,.1),(.6,.6,.2),M('#6a7288',0,.9));b.cone((0,0,.2),(0,0,1.7),.08,.05,CU());[b.tor((0,0,.5+.3*i),.13-.015*i,.035,GOLD()) for i in range(4)];b.ball((0,0,1.78),.15,M('#fff08a',0,.2,12 if p else 5))
    for i in range(3 if p else 1):a=i*2.1+.6;q=[V((0,0,1.78))];[q.append(q[-1]+V((.14*math.cos(a)+.06*(-1)**j,.1*math.sin(a),-.1+.12*(j%2)))) for j in range(3)];b.path(q,.03,.01,M('#fff08a',0,.2,10))
def valve(b,pose):
    p=pose in('wind','hit','walkA');k=IR();b.box((0,.05,.1),(.62,.5,.2),k);b.cone((0,.05,.2),(0,.05,1.0),.16,.16,CU());b.tor((0,.05,.45),.17,.045,BR());b.tor((0,.05,.95),.19,.05,BR());b.ball((0,.05,1.05),(.2,.2,.14),CU());b.tor((0,-.22,.75),.24,.045,M('#c8321e',.3,.4),(math.pi/2,0,0))
    for i in range(4):a=i*math.pi/4+.5*p;b.limb((-.23*math.cos(a),-.22,.75-.23*math.sin(a)),(.23*math.cos(a),-.22,.75+.23*math.sin(a)),.022,.022,M('#c8321e',.3,.4))
    b.ball((0,-.24,.75),.06,GOLD())
    for i in range(4 if p else 2):b.ball((.05*i,.05,1.28+.15*i),.12+.035*i,M('#eef2f6',0,1,.3,.7))
def coffer(b,pose):pass
L_=dict(harpy=harpy,stormling=stormling,griffon=griffon,roc=roc,gearling=gearling,sentinel=sentinel,walker=walker,boiler=boiler,crusher=crusher,colossus=colossus,egg=egg,phyl=phyl,iceblock=iceblock,tentacle=tentacle,pyre=pyre,rod=rod,valve=valve);ALLM.update(L_)
OBJ='egg phyl iceblock tentacle pyre rod valve'.split();BOSS2|={'roc','colossus'}
import bpy,os
N=AV[0].split(',');Q=len(AV)>1;fr=[int(x) for x in AV[1].split(',')] if Q else range(12);O='/tmp/m4' if Q else '/tmp/m3'
reset();setup(240,240,10 if Q else 22);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1
import shutil
for n in N:
    r=(420 if n in BOSS2 else 240);sc.render.resolution_x=sc.render.resolution_y=r
    for k in fr:
        o=f'{O}/{n}_{k:02d}.png'
        if not Q and os.path.exists(o):continue
        if n in OBJ and n!='tentacle' and k>1:
            shutil.copy(f'{O}/{n}_{[0,1][k%2]:02d}.png',o);continue
        clear()
        if n in('roc',):light('AREA',(-3,-4,5),380,'#fff0d8',2.5);light('AREA',(4,-2,2.5),110,'#9fc0ff',3);light('AREA',(-1.5,4,4),420,'#ffd9a0',2);cam((0,-9,3.1),(-.05,0,1.85),6.1)
        else:mstage(n)
        pose(n,k,-30 if n in OBJ and n!='tentacle' else -48);render(o)
print('ALLDONE')
