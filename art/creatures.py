from mons2 import *
def qlegs(b,S,pose,L,r=.1,h=.6,foot=None):
    for x,y,f in L:
        q=QF(pose,f,x,y);b.limb((x,y,h),(x*1.08,y+q*.4+.06,h*.5),r*1.15,r,S);b.limb((x*1.08,y+q*.4+.06,h*.5),(x,y+q,.08),r,r*.75,S);b.ball((x,y+q-.06,.07),(r*1.0,r*1.5,.07),foot or S)
Q4=((-.24,-.42,-.35),(.24,-.42,-.25),(-.25,.5,.2),(.25,.5,.2))
def teeth(b,c,n,w,l,up=-1,y=0):
    for i in range(n):x=(i/(n-1)-.5)*w;b.cone(V(c)+V((x,abs(x)*.35,0)),V(c)+V((x,abs(x)*.35+y,up*l)),l*.32,0,M(BONE),seg=6)
# grotto
def crab(b,pose,c='#d9502f'):
    S=M(c,0,.4);K=M('#f0c48a',0,.6);hit=pose in('hit','rec');piv(b,PV(pose,-.18));b.ball((0,.05,.55),(.62,.46,.34),S);b.ball((0,.02,.47),(.56,.44,.26),K)
    for i in range(7):a=i*.9;b.cone((.42*math.cos(a),.05+.3*math.sin(a),.78),(.52*math.cos(a),.05+.37*math.sin(a),.95),.07,0,M('#a8321e',0,.5),seg=7)
    for s in(-1,1):
        b.cone((s*.16,-.33,.72),(s*.2,-.42,1.02),.035,.03,S);b.ball((s*.2,-.43,1.06),.085,M('#16121a',0,.1));b.ball((s*.2-.02,-.5,1.09),.025,M('#ffffff',0,.3,1))
        for i in range(3):
            y=-.12+i*.2;k=.1*((pose=='walkA')==((i+(s>0))%2==0)) if pose[:4]=='walk' else 0;b.path([(s*.5,y,.5),(s*.88,y+.05,.62+k),(s*1.02,y-.02,.02+k)],.075,.03,S)
        up={'wind':.75,'hit':-.1,'rec':-.1}.get(pose,0) if s<0 or pose=='wind' else 0;e=V((s*.72,-.42,.68+up*.4));c_=V((s*(.6 if hit else .78),-.72-(.35 if hit else 0),.8+up));b.limb((s*.5,-.2,.6),e,.1,.1,S);b.limb(e,c_,.1,.12,S);b.ball(c_+V((0,-.1,.05)),(.2,.26,.2),S)
        o=.16 if not hit else .05;b.cone(c_+V((-.07,-.26,.12)),c_+V((-.02,-.58,.1+o)),.1,.01,S,seg=10);b.cone(c_+V((.07,-.26,-.02)),c_+V((.02,-.56,.0-o*.4)),.1,.01,K,seg=10)
def merrow(b,pose):
    S=M('#3f8fa8',0,.35);Y=M('#c8ead8',0,.5);F=M('#e0709a',0,.5);hit=pose in('hit','rec');w={'walkA':.2,'walkB':-.2}.get(pose,0);b.path([(0,0,.75),(w*.5,.12,.4),(w,.25,.14),(w*.6,.62,.12),(-w*.5,.9,.3)],.26,.07,S);e=V((-w*.5,.95,.36))
    for s in(-1,1):b.sheet([[e,e+V((s*.05,.02,.02))],[e+V((s*.2,.1,.2)),e+V((s*.3,.14,.02))],[e+V((s*.38,.2,.42)),e+V((s*.48,.2,.16))]],F)
    piv(b,PV(pose,.28));b.ball((0,0,.95),(.27,.2,.34),S);b.ball((0,-.12,.92),(.18,.12,.28),Y);R_,L,D=arms3(pose)
    for s,H in((V((-.28,0,1.12)),R_),(V((.28,0,1.12)),L)):b.limb(s,H,.085,.07,S);b.ball(H,.09,S);b.cone((s+H)/2,(s+H)/2+V((0,.2,.1)),.07,0,F,seg=6)
    h=V((0,-.05,1.5));b.ball(h,(.34,.32,.33),S);eyes(b,h,.33,'#ffe14a',.15,.085,2);b.box(h+V((0,-.31,-.13)),(.2,.04,.03),M('#1a3a4a'))
    for s in(-1,1):b.sheet([[h+V((s*.3,0,.14)),h+V((s*.3,.04,-.1))],[h+V((s*.58,.1,.3)),h+V((s*.55,.1,-.12))]],F)
    for i in range(5):b.cone(h+V((0,-.18+.12*i,.27)),h+V((0,-.08+.14*i,.5-.03*i)),.06,0,F,seg=6)
    D=D.normalized();b.cone(R_-D*.6,R_+D*.8,.03,.03,GOLD());n=D.cross(V((1,0,0)))
    for k in(-.14,0,.14):b.cone(R_+D*.75+V((k,0,0)),R_+D*(1.15 if k==0 else 1.05)+V((k*1.15,0,0)),.04,0,GOLD(),seg=6)
    b.cone(R_+D*.76+V((-.15,0,0)),R_+D*.76+V((.15,0,0)),.03,.03,GOLD())
def angler(b,pose):
    S=M('#3a3f6a',0,.4);Y=M('#8a7fb0',0,.6);hit=pose in('hit','rec');op={'hit':.75,'wind':.55,'rec':.2}.get(pose,.3)
    for i,x in enumerate((-.22,.22)):y=LY(pose,i,[-.2,.15][i]);b.limb((x,.05,.45),(x*1.1,y,.1),.09,.07,S);b.ball((x*1.1,y-.12,.06),(.15,.22,.05),Y)
    piv(b,PV(pose,.25));b.ball((0,.1,.86),(.52,.56,.48),S);b.ball((0,-.3,.72-op*.1),(.46,.34,.2),Y,(op*.6,0,0));b.ball((0,-.36,.86),(.42,.28,.1+op*.22),M('#4a0f1c',0,.6));teeth(b,(0,-.56,.98+op*.1),7,.66,.2);teeth(b,(0,-.58,.66-op*.12),6,.6,.17,1)
    eyes(b,V((0,0,1.12)),.5,'#ffe14a',.24,.1,2,0,-.82);b.path([(0,-.1,1.3),(0,-.2,1.65),(0,-.5,1.8),(0,-.78,1.66)],.04,.02,S);b.ball((0,-.8,1.58),.12,M('#9dffe0',0,.2,6))
    b.sheet([[(0,.5,1.2),(0,.6,.7)],[(0,.85,1.35),(0,.85,.6)],[(0,1.1,1.5),(0,1.1,.5)]],Y)
    for s in(-1,1):b.sheet([[(s*.48,.1,1.0),(s*.48,.15,.75)],[(s*.8,.25,1.1+FL(pose)*.4),(s*.78,.28,.7+FL(pose)*.4)]],Y)
def jelly(b,pose):
    z={'walkA':.12,'walkB':-.04,'wind':.2,'hit':.05}.get(pose,0);sq={'wind':.8,'hit':1.2,'walkA':1.1,'walkB':.92}.get(pose,1);C=M('#8a4fd8',0,.2);b.shell((0,0,1.15+z),.52,C,lambda v:v.z>-.15,sc=(1/sq**.5,1/sq**.5,sq));b.ball((0,0,1.2+z),(.3,.3,.24),M('#d070d0',0,.3));b.tor((0,0,1.08+z),.5/sq**.5,.05,M('#d8a0ff',0,.3))
    eyes(b,V((0,0,1.3+z)),.5,'#ffe9ff',.17,.085,5,0,-.97)
    for i in range(9):a=i*.7;r=.36;k=.14*math.sin(i*2+{'walkA':1,'walkB':3}.get(pose,0));y0=-.35 if pose=='hit' else 0;b.path([(r*math.cos(a),r*math.sin(a),1.05+z),(r*math.cos(a)*1.1+k,r*math.sin(a)+y0*.4,.72+z),(r*math.cos(a)*.8-k,r*math.sin(a)+y0,.38+z),(r*math.cos(a)+k,r*math.sin(a)+y0*1.6,.16+z)],.045,.015,M(['#b48af0','#f08ad8'][i%2],0,.3))
def kraken(b,pose):
    b.root.scale=(1.35,)*3;S=M('#7a2a4a',0,.4);Y=M('#f0b0a0',0,.6);hit=pose in('hit','rec');piv(b,PV(pose,.15));b.ball((0,.2,1.45),(.62,.66,.78),S,(-.25,0,0));b.ball((0,0,.75),(.58,.5,.42),S);h=V((0,-.1,1.0))
    for s in(-1,1):b.ball((s*.28,-.42,1.08),(.17,.1,.19),M('#ffd23a',0,.2,2.5));b.box((s*.28,-.51,1.08),(.05,.04,.24),M('#14060c'),bev=.02);b.box((s*.28,-.46,1.28),(.4,.1,.08),S,rot=(0,s*.4,0))
    for i in range(9):a=i*2.1;b.ball((.45*math.cos(a),.35+.4*math.sin(a),1.65+.12*(i%4)),.07,Y)
    for i in range(8):
        s=-1 if i%2 else 1;t=i//2;b0=V((s*(.2+.1*t),-.25+.22*t,.45));ph={'walkA':.25,'walkB':-.25}.get(pose,0)*(1 if i%4<2 else -1)
        if t==0:
            e={'idle':[(s*.75,-.6,.5),(s*1.0,-.75,1.0),(s*.85,-.85,1.45)],'wind':[(s*.8,-.3,.9),(s*1.05,.05,1.6),(s*.75,.2,2.15)],'hit':[(s*.5,-.9,.75),(s*.4,-1.35,.4),(s*.25,-1.75,.1)],'rec':[(s*.6,-.85,.5),(s*.55,-1.2,.15),(s*.4,-1.5,.06)]}.get(pose,[(s*.75,-.6,.5),(s*1.0,-.75,1.0+ph),(s*.85,-.85,1.4+ph)])
        else:e=[(s*(.7+.12*t),-.35+.35*t,.16),(s*(1.05+.08*t),-.45+.45*t+ph,.1),(s*(1.2+.05*t),-.6+.5*t+ph,.35)]
        P=[tuple(b0)]+e;b.path(P,.19,.04,S)
        for k in range(1,4):b.ball(V(P[k])+V((0,-.07,-.02)),.06,Y)
    for i in range(7):a=math.pi*i/6;b.cone((.4*math.cos(a),.05,1.98+.1*math.sin(a)),(.6*math.cos(a),.0,2.3+.28*math.sin(a)),.07,.02,M('#ff9a6a',0,.5,.6),seg=6)
# tomb
def scarab(b,pose):
    S=M('#1f5fa8',.6,.25);G=GOLD();piv(b,PV(pose,-.35));op={'wind':.6,'hit':.35}.get(pose,0)
    for s in(-1,1):b.ball((s*(.19+op*.2),.15,.5+op*.15),(.27,.5,.3),S,(0,s*-op,0))
    b.box((0,.1,.76),(.05,.8,.06),G);b.ball((0,-.38,.46),(.32,.24,.23),G);b.ball((0,-.62,.42),(.2,.16,.15),S);b.path([(0,-.72,.5),(0,-.95,.66),(0,-.9,.9)],.07,.02,G)
    for s in(-1,1):
        b.ball((s*.12,-.74,.5),.05,M('#ff4a4a',0,.2,3))
        for i in range(3):k=.1*((pose=='walkA')==((i+(s>0))%2==0)) if pose[:4]=='walk' else 0;y=-.25+i*.3;b.path([(s*.3,y,.4),(s*.6,y-.1+.12*i,.5+k),(s*.78,y-.15+.2*i,.02+k)],.055,.025,M('#14304a',.4,.4))
def mummy(b,pose):
    S=M('#d8c8a0',0,.95);K=M('#b8a67c',0,.95);P=pose if pose!='idle' else 'idle';R_,L,D,_=biped(b,S,P)
    if pose in('idle','walkA','walkB'):pass
    for z,r in((.62,.34),(.76,.34),(.92,.34),(1.06,.31)):b.tor((0,0,z),r,.03,K,(.12*math.sin(z*20),.1*math.cos(z*17),0),sc=(1,.82,1))
    h=V((0,-.04,1.46));b.ball(h,(.35,.33,.35),S)
    for z in(-.2,-.06,.16,.27):b.tor(h+V((0,0,z)),.35*math.sqrt(1-(z/.37)**2),.03,K,(.1*math.sin(z*30),.15,0))
    b.box(h+V((0,-.31,.05)),(.46,.06,.12),M('#14100c'));eyes(b,h,.34,'#59e0d0',.12,.055,7,.05,-.98);b.path([R_,R_+V((-.05,.1,-.3)),R_+V((.02,.05,-.5))],.035,.02,S);b.path([h+V((.2,.28,-.1)),h+V((.3,.5,-.3)),h+V((.25,.62,-.1))],.04,.02,S)
def scorpion(b,pose):
    S=M('#8a3f1f',0,.35);K=M('#e0a040',0,.4);hit=pose in('hit','rec');piv(b,PV(pose,-.15));b.ball((0,.1,.42),(.34,.5,.24),S);b.ball((0,-.35,.42),(.28,.24,.2),S)
    for i in range(3):b.tor((0,-.05+.2*i,.46),.31,.03,K,(1.57,0,0),sc=(1,.72,1))
    T={'wind':[(0,.55,.5),(0,.95,.8),(0,1.0,1.35),(0,.75,1.75),(0,.45,1.8)],'hit':[(0,.5,.55),(0,.7,1.1),(0,.2,1.6),(0,-.45,1.45),(0,-.95,.95)],'rec':[(0,.5,.55),(0,.75,1.1),(0,.35,1.55),(0,-.2,1.45),(0,-.6,1.1)]}.get(pose,[(0,.55,.5),(0,.9,.85),(0,.85,1.35),(0,.45,1.6),(0,.1,1.5)]);b.path(T,.17,.1,S)
    for p in T[1:]:b.ball(p,.15,K if T.index(p)%2 else S)
    e=V(T[-1]);b.cone(e,e+V((0,-.3,-.25)),.1,0,M('#8dff5a',0,.3,2.5),seg=10)
    for s in(-1,1):
        b.ball((s*.12,-.55,.52),.06,M('#ffe14a',0,.2,3));c=V((s*(.45 if hit else .55),-.95 if hit else -.8,.42+(.2 if pose=='wind' else 0)));b.path([(s*.25,-.4,.4),(s*.55,-.55,.5),c],.08,.09,S);b.ball(c,(.17,.22,.14),S);b.cone(c+V((-.06,-.15,0)),c+V((-.03,-.42,.05)),.07,0,K,seg=8);b.cone(c+V((.06,-.15,0)),c+V((.03,-.42,.0)),.07,0,K,seg=8)
        for i in range(4):k=.12*((pose=='walkA')==((i+(s>0))%2==0)) if pose[:4]=='walk' else 0;y=-.2+i*.2;b.path([(s*.3,y,.4),(s*.68,y-.1+.1*i,.62+k),(s*.95,y-.15+.16*i,.02+k)],.06,.025,S)
def jackal(b,pose):
    S=M('#23212e',0,.5);R_,L,D,_=biped(b,S,pose);b.cone((0,0,.36),(0,0,.72),.36,.29,M('#f2ead8',0,.8));b.box((0,-.33,.5),(.14,.05,.36),GOLD());b.tor((0,0,.72),.3,.05,GOLD());b.tor((0,0,1.12),.27,.075,GOLD(),sc=(1,.85,1));b.tor((0,0,1.14),.2,.05,M('#1f5fa8',.4,.3),sc=(1,.85,1));h=V((0,-.05,1.48));b.ball(h,(.28,.3,.29),S);b.cone(h+V((0,-.16,-.04)),h+V((0,-.58,-.1)),.16,.07,S);b.ball(h+V((0,-.59,-.08)),.05,M('#000000'))
    for s in(-1,1):b.cone(h+V((s*.15,.04,.2)),h+V((s*.2,.06,.66)),.1,.01,S,seg=10);b.cone(h+V((s*.15,-.0,.24)),h+V((s*.19,.02,.56)),.055,.0,GOLD(),seg=8);b.sheet([[h+V((s*.2,.16,.12)),h+V((s*.3,-.02,.05))],[h+V((s*.26,.2,-.25)),h+V((s*.34,-.02,-.3))],[h+V((s*.26,.1,-.5)),h+V((s*.3,-.12,-.52))]],M('#1f5fa8',.2,.5))
    eyes(b,h,.28,'#ffd23a',.12,.05,6,.06,-.86);D=V((0,-.1,1)) if pose not in('hit','rec') else V((0,-.7,.8));D.normalize();b.cone(R_-D*.75,R_+D*.8,.035,.035,GOLD());b.tor(R_+D*1.0,.15,.04,GOLD(),(1.57,0,0));b.ball(R_+D*1.0,.1,M('#59e0d0',0,.2,8 if pose in('hit','wind') else 3))
def coffin(b,pose):
    hit=pose in('hit','rec');G=GOLD();N=M('#1f4f8a',.3,.4);op={'hit':1.1,'wind':.15,'rec':.5}.get(pose,.22)
    for i,x in enumerate((-.22,.22)):y=LY(pose,i,[-.15,.15][i]);b.cone((x,y,.0),(x,y*.5,.3),.13,.1,M('#d8c8a0',0,.9));b.ball((x,y-.08,.07),(.14,.2,.08),M('#d8c8a0',0,.9))
    piv(b,PV(pose,.2));b.box((0,.14,1.02),(.86,.34,1.5),N,bev=.12);b.box((0,-.02,1.02),(.68,.1,1.34),M('#0a0810'),bev=.05)
    eyes(b,V((0,0,1.42)),.1,'#8dff5a',.13,.065,9,0,-1.0)
    for s in(-1,1):b.path([(s*.2,-.05,1.05),(s*.32,-.45-.4*hit,1.0+(.3 if pose=='wind' else 0)),(s*.25,-.65-.5*hit,.9+(.4 if pose=='wind' else 0))],.07,.06,M('#d8c8a0',0,.95))
    p=bpy.data.objects.new('u',None);bpy.context.collection.objects.link(p);p.parent=b.up;p.location=(.43,-.04,1.02);p.rotation_euler=(0,0,-op);b.up=p
    b.box((-.43,-.1,0),(.88,.16,1.52),G,bev=.12);b.box((-.43,-.18,-.15),(.5,.06,.9),N,bev=.04);b.ball((-.43,-.2,.46),(.2,.12,.23),M('#e8c890',.3,.4));b.box((-.43,-.2,.16),(.08,.08,.22),N)
    for s in(-1,1):b.ball((-.43+s*.075,-.31,.48),(.035,.02,.025),M('#14100c'));b.box((-.43+s*.22,-.17,.42),(.1,.1,.5),N,bev=.04);b.limb((-.43+s*.2,-.2,.0),(-.43-s*.12,-.24,-.2),.05,.05,M('#e8c890',.3,.4))
def sphinx(b,pose):
    b.root.scale=(1.35,)*3;S=M('#dcae6a',0,.7);G=GOLD();N=M('#1f4f9a',.3,.4);hit=pose in('hit','rec');qlegs(b,S,pose,((-.32,-.35,-.45),(.32,-.35,-.1),(-.34,.65,.15),(.34,.65,.15)),.16,.75);piv(b,PV(pose,-.2));b.ball((0,.25,.9),(.44,.75,.42),S);b.ball((0,-.3,1.05),(.42,.38,.46),S);b.tor((0,-.3,1.32),.34,.1,G,(.2,0,0));b.tor((0,-.3,1.38),.26,.06,N,(.2,0,0))
    b.path([(0,.95,.95),(.1,1.3,1.1),(.25,1.4,1.5),(.15,1.3,1.75)],.08,.05,S);b.ball((.15,1.3,1.78),.12,M('#5a3a22'));h=V((0,-.42,1.85));b.ball(h,(.28,.27,.32),M('#c98a5a',0,.5));eyes(b,h,.27,'#59e0ff',.11,.055,6,.02,-.95);b.box(h+V((0,-.25,-.16)),(.12,.03,.025),M('#6b2a25'));b.cone(h+V((0,-.22,-.28)),h+V((0,-.28,-.55)),.05,.04,N)
    b.shell(h+V((0,.04,.04)),.36,G,lambda v:v.z>-.2 and(v.y>-.45 or v.z>.5))
    for s in(-1,1):
        b.sheet([[h+V((s*.3,.15,.2)),h+V((s*.32,-.1,.1))],[h+V((s*.46,.16,-.2)),h+V((s*.44,-.12,-.22))],[h+V((s*.42,.05,-.55)),h+V((s*.34,-.16,-.55))]],N);[b.box(h+V((s*.4,-.1,-.1-.16*i)),(.16,.06,.04),G,rot=(0,s*.2,0)) for i in range(3)]
    b.path([h+V((0,-.28,.28)),h+V((0,-.42,.45)),h+V((0,-.34,.62))],.05,.03,G);wings(b,M('#e8c46a',.2,.5),G,1.0,1.2,.2,FL(pose))
# manor
def bat(b,pose):
    z={'walkA':.1,'walkB':-.08,'wind':.15}.get(pose,0);b.root.location=(0,0,z);S=M('#4a3a5a',0,.8);b.ball((0,0,.95),(.28,.24,.28),S);h=V((0,-.12,1.2));b.ball(h,(.26,.24,.24),S);eyes(b,h,.25,'#ff4a4a',.11,.06,3);b.ball(h+V((0,-.25,-.06)),(.06,.05,.04),M('#8a5a6a'))
    for s in(-1,1):b.cone(h+V((s*.14,.02,.14)),h+V((s*.26,.05,.48)),.11,.01,S,seg=10);b.cone(h+V((s*.06,-.24,-.12)),h+V((s*.06,-.26,-.24)),.025,0,M(BONE),seg=6);b.limb((s*.1,.02,.7),(s*.12,-.02,.55),.04,.03,S)
    wings(b,M('#6a4a7a',0,.7),S,.8,1.0,.08,{'idle':0,'walkA':.45,'walkB':-.5,'wind':.55,'hit':-.3,'rec':0}[pose])
def werewolf(b,pose):
    F=M('#6a5a50',0,.95);K=M('#3f342e',0,.95);R_,L,D,S=biped(b,F,pose,fat=1.1,arm=.13,hand=.15);b.ball((0,-.05,1.0),(.42,.32,.36),K);b.cone((0,0,.4),(0,0,.66),.36,.33,M('#3a4a7a',0,.9),9)
    for i in range(10):a=i*.63;b.cone((.3*math.cos(a),.22*math.sin(a),1.2),(.5*math.cos(a),.4*math.sin(a),1.1),.13,0,K,seg=6)
    for H in(R_,L):
        for i in(-1,0,1):b.cone(H+V((i*.06,-.06,0)),H+V((i*.1,-.3,-.1)),.035,0,M(BONE),seg=6)
    h=V((0,-.2,1.45));b.ball(h,(.28,.3,.27),F);b.cone(h+V((0,-.18,-.05)),h+V((0,-.55,-.08)),.17,.09,F);b.ball(h+V((0,-.56,-.04)),.06,M('#141016'));op=.22 if pose in('hit','wind') else .07;b.cone(h+V((0,-.14,-.13)),h+V((0,-.46,-.12-op)),.12,.06,F)
    teeth(b,h+V((0,-.46,-.12)),4,.16,.1)
    for s in(-1,1):b.cone(h+V((s*.16,.04,.18)),h+V((s*.25,.08,.5)),.1,0,K,seg=8)
    eyes(b,h,.28,'#ffd23a',.12,.055,6,.07,-.85);b.path([(0,.25,.6),(0,.55,.55),(.05,.8,.75)],.11,.04,F)
def gargoyle(b,pose):
    b.root.scale=(1.1,)*3;S=M('#7a7f8a',0,.95);R_,L,D,_=biped(b,S,pose,fat=1.3,arm=.15,hand=.17);b.ball((0,-.08,.95),(.42,.34,.36),M('#8a909c',0,.95));h=V((0,-.2,1.42));b.ball(h,(.3,.28,.28),S);b.box(h+V((0,-.2,-.16)),(.34,.22,.14),S,bev=.05);eyes(b,h,.28,'#ff8a3a',.12,.055,7,.04,-.92);teeth(b,h+V((0,-.31,-.1)),2,.2,.14,1)
    for s in(-1,1):b.path([h+V((s*.18,0,.18)),h+V((s*.36,.06,.36)),h+V((s*.34,.04,.6))],.08,.015,S);b.cone(h+V((s*.26,.02,0)),h+V((s*.5,.12,.1)),.08,0,S,seg=8)
    wings(b,M('#6a6f7a',0,.95),S,.75,1.1,.25,FL(pose));b.path([(0,.28,.5),(0,.65,.3),(.12,.9,.4)],.1,.04,S)
    for i in range(5):a=i*2.3;b.box((.36*math.cos(a),-.2+.1*math.sin(a),.7+.12*i),(.12,.08,.03),M('#5f7a4a',0,1),rot=(a,a,0),bev=.01)
def harmor(b,pose):
    K=M('#8a909c',.85,.35);G='#7de8ff';R_,L,D=arms3(pose)
    for i,x in enumerate((-.2,.2)):y=LY(pose,i,[-.2,.15][i]);b.limb((x,0,.52),(x,y,.14),.14,.12,K);b.ball((x,y-.08,.1),(.15,.23,.11),K);b.ball((x,y*.5-.1,.34),.1,K)
    piv(b,PV(pose,.25));b.ball((0,0,.92),(.36,.28,.36),K);b.box((0,-.27,.95),(.08,.06,.44),M('#b03a2e',0,.5));b.cone((0,0,.42),(0,0,.7),.37,.31,M('#4a2a3a',0,.9));b.tor((0,0,.7),.32,.045,M('#3d2416'));b.tor((0,0,1.2),.2,.05,GOLD())
    for s,H in((V((-.42,0,1.12)),R_),(V((.42,0,1.12)),L)):e=(s+H)/2+V((.1*(1 if s.x>0 else -1),.05,-.1));b.ball(s,(.21,.2,.18),K);b.limb(s,e,.11,.1,K);b.limb(e,H,.11,.1,K);b.ball(H,.12,K)
    for i in range(6):a=i*1.05;b.cone((.1*math.cos(a),.1*math.sin(a),1.2),(.06*math.cos(a+.5),.06*math.sin(a+.5),1.62+.16*math.sin(i*2)),.1,0,M(G,0,.3,3,.85),seg=8)
    eyes(b,V((0,-.02,1.42)),.12,'#ffffff',.09,.05,9,0,-1);sword(b,R_,D,1.0,M('#6a7080',.8,.45),.15);shield(b,L+V((0,-.14,0)),'round')
def banshee(b,pose):
    r=robeghost(b,pose if pose in('idle','hit','wind','rec') else pose,'#c8d8e8','#9fb8ff',1.45);H=r[3];W=M('#f2f8ff',0,.6,.6)
    for i in range(9):a=.5+i*.27;k={'walkA':.15,'walkB':-.15}.get(pose,0);b.path([H+V((.36*math.cos(a),.25*math.sin(a),.25)),H+V((.55*math.cos(a)+k,.45*math.sin(a)+.1,.1+.1*math.sin(i))),H+V((.6*math.cos(a)-k,.75*math.sin(a)+.2,-.2+.15*math.cos(i*2)))],.05,.015,W)
    b.ball(H+V((0,-.31,-.14)),(.1,.06,.16 if pose in('hit','wind') else .06),M('#1a2a5a',0,.4))
    if pose=='hit':
        for q,rr in((-.6,.18),(-.85,.3),(-1.1,.42)):b.tor(H+V((0,q,-.12)),rr,.025,M('#9fb8ff',0,.3,5,.8),dirz=(0,-1,0))
def scarecrow(b,pose):
    S=M('#c89a4a',0,1);C=M('#5a4a7a',0,.95);R_,L,D=arms3(pose);hit=pose in('hit','rec');b.cone((0,0,0),(0,0,1.2),.05,.05,M(WOOD));piv(b,PV(pose,.3));b.ball((0,0,.88),(.3,.24,.32),C);b.box((.12,-.22,.85),(.14,.04,.14),M('#b0502c',0,.9),rot=(0,0,.2),bev=.01)
    for i in range(9):a=i*.7;b.cone((.22*math.cos(a),.18*math.sin(a),.62),(.34*math.cos(a),.28*math.sin(a),.32),.045,.01,S,seg=5)
    for s,H in((V((-.26,0,1.1)),R_),(V((.26,0,1.1)),L)):b.limb(s,H,.08,.07,C);[b.cone(H,H+V((.12*math.cos(i*1.3),-.12,.14*math.sin(i*1.3))),.025,0,S,seg=5) for i in range(5)]
    P=M('#f08a2a',0,.5);h=V((0,-.03,1.5))
    for i in range(8):a=i*math.pi/4;b.ball(h+V((.17*math.cos(a),.15*math.sin(a),0)),(.23,.22,.31),P)
    b.path([h+V((0,0,.28)),h+V((.04,.03,.42)),h+V((.12,.02,.48))],.05,.03,M('#5f7a34'));gl='#ffe14a';e=9 if pose in('wind','hit') else 4
    for s in(-1,1):b.cone(h+V((s*.15,-.34,.03)),h+V((s*.15,-.36,.2)),.085,.01,M(gl,0,.3,e),seg=3)
    for i in range(5):b.box(h+V(((i-2)*.085,-.36+abs(i-2)*.02,-.12+abs(i-2)*.035)),(.07,.05,.09 if i%2 else .05),M(gl,0,.3,e),bev=0)
    b.cone(h+V((0,.04,.25)),h+V((.05,.14,.7)),.27,.03,C,16);b.tor(h+V((0,.03,.27)),.33,.05,C)
def vampire(b,pose):
    b.root.scale=(1.32,)*3;K=M('#1d1822',0,.5);S=M('#d8d0dc',0,.45);RD_=M('#a3182a',0,.6);hit=pose in('hit','rec');R_,L,D=arms3(pose)
    for i,x in enumerate((-.17,.17)):y=LY(pose,i,[-.2,.15][i]);b.limb((x,0,.6),(x,y,.12),.12,.09,K);b.ball((x,y-.08,.08),(.11,.2,.08),K)
    piv(b,PV(pose,.22));b.ball((0,0,.98),(.3,.23,.38),K);b.box((0,-.21,1.02),(.16,.06,.4),RD_,rot=(-.06,0,0));b.ball((0,-.25,1.2),.06,M('#ff3a4a',0,.2,3));sp={'wind':1.5,'hit':.9,'walkA':1.1,'walkB':1.05}.get(pose,1)
    for s in(-1,1):b.sheet([[(s*.05,.16,1.36),(s*.2,.1,1.38),(s*.36,-.02,1.3)],[(s*.1,.34,.9),(s*.42*sp,.26,.95),(s*.62*sp,.0,1.0)],[(s*.14,.5,.4),(s*.6*sp,.4,.45),(s*.85*sp,.05,.5)],[(s*.16,.6,.08),(s*.66*sp,.5,.12),(s*.95*sp,.1,.2)]],RD_);b.sheet([[(s*.1,.2,1.32),(s*.34,.02,1.28)],[(s*.22,.28,1.6),(s*.46,.08,1.62)],[(s*.26,.26,1.85),(s*.5,.1,1.78)]],K)
    for s,H in((V((-.3,0,1.24)),R_+V((0,0,.2))),(V((.3,0,1.24)),L+V((0,0,.2)))):
        b.limb(s,H,.09,.08,K);b.ball(H,.085,S)
        for i in(-1,0,1):b.cone(H+V((i*.045,-.04,0)),H+V((i*.08,-.26,-.05)),.025,0,S,seg=6)
        if pose in('hit','wind'):b.ico(H+V((0,-.2,.12)),.13,M('#ff2a4a',0,.3,7))
    h=V((0,-.05,1.66));b.ball(h,(.27,.26,.32),S);eyes(b,h,.26,'#ff3a4a',.1,.05,7,.03,-.98);b.shell(h+V((0,.02,.02)),.31,K,lambda v:v.z>-.1 and(v.y>-.2 or v.z>.62));b.cone(h+V((0,-.22,.3)),h+V((0,-.28,.14)),.09,.0,K,seg=8)
    for s in(-1,1):b.cone(h+V((s*.05,-.25,-.14)),h+V((s*.05,-.27,-.26)),.022,0,M('#ffffff'),seg=6);b.cone(h+V((s*.24,0,.0)),h+V((s*.42,.08,.16)),.07,0,S,seg=8)
# newcomers for the older dungeons
def minotaur(b,pose):
    b.root.scale=(1.12,)*3;F=M('#7a4a30',0,.9);R_,L,D,S=biped(b,F,pose,fat=1.4,arm=.17,hand=.16);b.ball((0,-.05,1.02),(.5,.36,.36),M('#5a3422',0,.95));b.cone((0,0,.36),(0,0,.66),.46,.42,M('#8a2f26',0,.9));b.tor((0,0,.66),.43,.05,GOLD());h=V((0,-.22,1.5));b.ball(h,(.28,.28,.27),F);b.ball(h+V((0,-.27,-.09)),(.19,.17,.15),M('#c99a7a',0,.7));b.tor(h+V((0,-.44,-.13)),.06,.018,GOLD(),(1.2,0,0));eyes(b,h,.28,'#ff4a3a',.14,.05,6,.06,-.82)
    for s in(-1,1):b.path([h+V((s*.2,.04,.14)),h+V((s*.5,.0,.2)),h+V((s*.68,-.12,.42)),h+V((s*.62,-.24,.64))],.11,.015,M(BONE));b.cone(h+V((s*.24,.06,0)),h+V((s*.46,.1,-.06)),.08,.01,F,seg=8)
    axe(b,R_,D)
def wasp(b,pose):
    b.root.location=(0,0,.35+{'walkA':.08,'walkB':-.05,'wind':.15}.get(pose,0));Y=M('#f0b82a',0,.35);K=M('#23202a',0,.35);piv(b,PV(pose,-.5));b.ball((0,-.1,.85),(.26,.28,.25),K)
    for i in range(5):b.ball((0,.2+.15*i,.78-.07*i-.02*i*i),(.28-.035*i,.14,.27-.035*i),Y if i%2==0 else K)
    b.cone((0,.9,.15),(0,.75,-.22) if pose!='hit' else (0,.4,-.35),.07,0,M('#ff5a3c',0,.3,2),seg=8);h=V((0,-.42,.95));b.ball(h,(.22,.2,.22),Y)
    for s in(-1,1):
        b.ball(h+V((s*.13,-.1,.04)),(.1,.12,.14),M('#8a1f3a',0,.1,.4));b.path([h+V((s*.06,-.1,.18)),h+V((s*.16,-.3,.38)),h+V((s*.2,-.48,.34))],.025,.015,K);f=FL(pose)
        for y,l in((0,.95),(.18,.7)):b.sheet([[(s*.12,y-.1,1.05),(s*.12,y+.1,1.05)],[(s*l*.6,y-.12,1.3+f),(s*l*.6,y+.22,1.28+f)],[(s*l,y,1.42+f*1.5),(s*l,y+.25,1.36+f*1.5)]],M('#d8f0ff',0,.2,.4,.6),.01)
        for i in range(3):b.path([(s*.16,-.2+.12*i,.68),(s*.32,-.28+.14*i,.5),(s*.26,-.3+.16*i,.28)],.03,.015,K)
def owlbear(b,pose):
    b.root.scale=(1.12,)*3;F=M('#7a5a3a',0,.95);P=M('#c8a878',0,.9);R_,L,D,S=biped(b,F,pose,fat=1.5,arm=.18,hand=.18);b.ball((0,-.16,.88),(.36,.34,.4),P)
    for H in(R_,L):
        for i in(-1,0,1):b.cone(H+V((i*.08,-.08,0)),H+V((i*.12,-.34,-.1)),.045,0,M('#2a2420'),seg=6)
    h=V((0,-.1,1.5));b.ball(h,(.42,.38,.36),F)
    for s in(-1,1):b.ball(h+V((s*.17,-.27,.05)),(.18,.12,.18),P);b.ball(h+V((s*.17,-.36,.05)),(.11,.06,.11),M('#ffb02e',0,.2,1.5));b.ball(h+V((s*.17,-.42,.05)),.05,M('#14100c'));b.cone(h+V((s*.2,0,.24)),h+V((s*.42,.02,.56)),.14,0,F,seg=8)
    op=.14 if pose in('hit','wind') else .02;b.cone(h+V((0,-.34,-.06)),h+V((0,-.6,-.2)),.1,.01,M('#e0a040',0,.4),seg=8);b.cone(h+V((0,-.32,-.14)),h+V((0,-.48,-.22-op)),.07,.01,M('#c08030',0,.4),seg=8)
    for i in range(14):a=i*.9;b.cone((.42*math.cos(a),.3*math.sin(a),1.22-.04*(i%3)),(.58*math.cos(a),.42*math.sin(a),1.0-.06*(i%3)),.11,.01,[F,P,M('#5a4028',0,.95)][i%3],seg=5)
def basilisk(b,pose):
    S=M('#5f8a3a',0,.5);Y=M('#e8d59a',0,.6);hit=pose in('hit','rec')
    for s in(-1,1):
        for i in range(3):y=-.35+i*.42;q=QF(pose,-.1,s,-1 if i%2 else 1);b.limb((s*.28,y,.42),(s*.6,y+q,.3),.1,.08,S);b.limb((s*.6,y+q,.3),(s*.62,y+q-.05,.06),.08,.06,S);b.ball((s*.62,y+q-.12,.05),(.1,.16,.05),S)
    piv(b,PV(pose,-.2));b.ball((0,.05,.5),(.36,.72,.3),S);b.ball((0,0,.4),(.3,.66,.22),Y);b.path([(0,.65,.45),(.1,1.05,.3),(.35,1.35,.2),(.65,1.4,.25)],.2,.04,S);h=V((0,-.78-.15*hit,.72));b.path([(0,-.45,.55),h],.24,.2,S);b.ball(h,(.27,.3,.22),S);op=.3 if pose in('hit','wind') else .08;b.cone(h+V((0,-.14,.02)),h+V((0,-.5,.0)),.2,.12,S);b.cone(h+V((0,-.12,-.1)),h+V((0,-.42,-.1-op)),.17,.1,Y);teeth(b,h+V((0,-.44,-.06)),5,.2,.12)
    for s in(-1,1):b.ball(h+V((s*.18,-.12,.16)),.095,M('#c07bff',0,.2,6))
    for i in range(9):b.cone((0,-.75+.2*i,.92-.04*abs(i-3)-.05*max(0,i-5)),(0,-.68+.2*i,1.22-.05*abs(i-3)-.06*max(0,i-5)),.09,0,M('#d9603a'),seg=6)
def yeti(b,pose):
    b.root.scale=(1.15,)*3;F=M('#f0f4fa',0,1);B_=M('#6a8ab8',0,.7);R_,L,D,S=biped(b,F,pose,fat=1.5,arm=.2,hand=.19);b.ball((0,-.14,.95),(.4,.34,.36),F);random.seed(3)
    for i in range(22):a=i*2.4;z=.55+.032*i;b.cone((.42*math.cos(a),.33*math.sin(a),z+.1),(.56*math.cos(a),.44*math.sin(a),z-.12),.1,.01,F,seg=5)
    for H in(R_,L):b.ball(H+V((0,-.08,-.02)),(.14,.12,.13),B_)
    h=V((0,-.2,1.45));b.ball(h,(.34,.3,.33),F);b.ball(h+V((0,-.16,-.04)),(.24,.18,.24),B_);eyes(b,h,.32,'#59c2ff',.1,.05,6,.05,-1.02);b.box(h+V((0,-.34,-.14)),(.2,.04,.07),M('#1a2a4a'));teeth(b,h+V((0,-.35,-.17)),2,.14,.12,1)
    for s in(-1,1):b.path([h+V((s*.24,0,.16)),h+V((s*.46,.04,.26)),h+V((s*.5,.0,.5))],.09,.015,M('#8a9ab8'))
NEWC=dict(crab=crab,merrow=merrow,angler=angler,jelly=jelly,kraken=kraken,scarab=scarab,mummy=mummy,scorpion=scorpion,jackal=jackal,coffin=coffin,sphinx=sphinx,bat=bat,werewolf=werewolf,gargoyle=gargoyle,harmor=harmor,banshee=banshee,scarecrow=scarecrow,vampire=vampire,minotaur=minotaur,wasp=wasp,owlbear=owlbear,basilisk=basilisk,yeti=yeti)
ALLM={**MON,**NEW,**NEWC};BOSS2=BOSS|{'kraken','sphinx','vampire'};MP=['idle','walkA','walkB','wind','hit','rec']
def mstage(n):
    light('AREA',(-3,-4,5),380,'#fff0d8',2.5);light('AREA',(4,-2,2.5),110,'#9fc0ff',3);light('AREA',(-1.5,4,4),420,'#ffd9a0',2)
    if n in('dragon','voiddragon','kraken','sphinx'):cam((0,-9,3.1),(-.1,0,1.75),5.4)
    elif n=='broodqueen':cam((0,-9,3.1),(0,0,1.3),5.2)
    elif n in BOSS2:cam((0,-9,3.1),(-.25,0,1.7),4.6)
    else:cam((0,-8,2.75),(-.2,0,1.05),3.6)
def mon(n,p,yaw=-48):
    b=B();ALLM[n](b,p);big=n in BOSS2;b.root.rotation_euler=(0,0,math.radians(yaw));l=b.root.location;s=b.root.scale
    dx,dz,sx,sz={'idle':(0,0,1,1),'walkA':(0,-.02,1,.985),'walkB':(0,-.02,1,.985),'wind':(.14,0,1.05,.93),'hit':(-.2,0,.98,1.04),'rec':(-.12,0,1.04,.95)}[p]
    b.root.location=(l.x+dx,l.y,l.z+dz);b.root.scale=(s.x*sx,s.y*sx,s.z*sz);return b
