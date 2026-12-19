from heroes import *
BONE='#e6dcc0'
def arms3(pose,a=1):
    return {'idle':(V((-.55,-.25,.8)),V((.55,-.25,.8)),V((0,-.4,1))),'walkA':(V((-.55,-.42,.84)),V((.55,-.02,.78)),V((0,-.5,1))),'walkB':(V((-.55,-.02,.78)),V((.55,-.42,.84)),V((0,-.25,1))),'wind':(V((-.62,.32,1.45)),V((.5,-.45,1.0)),V((-.1,.75,.75))),'hit':(V((-.3,-.8,1.0)),V((.3,-.75,.95)),V((.1,-1,-.1))),'rec':(V((-.25,-.62,.68)),V((.42,-.5,.8)),V((.15,-1,-.45)))}[pose]
def LY(p,i,v):return v if p in('hit','rec') else {'walkA':(-.27,.24),'walkB':(.24,-.27),'wind':(.14,-.12)}.get(p,(0,0))[i]
def PV(p,v):return {'hit':v,'rec':v*.6,'wind':-v*.8,'walkA':abs(v)*.25,'walkB':abs(v)*.25}.get(p,0)
def QF(p,f,x,y):
    if p in('hit','rec'):return f
    if p=='wind':return .12 if y<0 else -.1
    if p[:4]=='walk':return .24*(1 if ((x>0)==(y>0))==(p=='walkA') else -1)
    return 0
def FL(p):return {'hit':-.12,'rec':.05,'wind':.42,'walkA':.3,'walkB':-.28}.get(p,0)
def eyes(b,h,r,col='#16121a',dx=.15,sz=.07,em=0,z=.03,y=-.88):
    for x in(-dx,dx):
        b.ball(h+V((x,r*y,z)),(sz,sz*.7,sz*1.15),M(col,0,.2,em))
        if not em:b.ball(h+V((x-.015,r*y-sz*.6,z+.03)),sz*.3,M('#ffffff',0,.3,1))
def piv(b,l):
    p=bpy.data.objects.new('u',None);bpy.context.collection.objects.link(p);p.parent=b.root;p.rotation_euler=(l,0,0);b.up=p
def biped(b,skin,pose,legs=True,torso=None,fat=1,arm=.11,hand=.12):
    S=M(skin,0,.65) if isinstance(skin,str) else skin;R,L,D=arms3(pose);hit=pose in('hit','rec')
    if legs:
        for x,y in((-.2*fat,LY(pose,0,-.2)),(.2*fat,LY(pose,1,.15))):b.limb((x,0,.5),(x,y,.13),.14*fat**.5,.11*fat**.5,S);b.ball((x,y-.08,.09),(.14,.2,.1),S)
    piv(b,PV(pose,.25));b.ball((0,0,.86),(.32*fat,.26*fat,.36*fat**.5),torso or S)
    for s,H in((V((-.33*fat,0,1.05)),R),(V((.33*fat,0,1.05)),L)):
        e=(s+H)/2+V((.12*(1 if s.x>0 else -1),.05,-.1));b.limb(s,e,arm,arm*.85,S);b.limb(e,H,arm*.85,arm*.75,S);b.ball(H,hand,S)
    return R,L,D,S
def goblin(b,pose,king=False):
    R,L,D,S=biped(b,'#7fae3c',pose,fat=1);h=V((0,-.05,1.45));b.ball(h,(.4,.37,.33),S)
    for x in(-1,1):b.cone(h+V((x*.33,.02,.02)),h+V((x*.82,.1,.22)),.13,.01,S,seg=12);b.cone(h+V((x*.12,-.33,-.17)),h+V((x*.12,-.38,-.05)),.03,.005,M(BONE),seg=8)
    eyes(b,h,.4,'#ffd23a',.15,.085,1.2);b.ball(h+V((-.15,-.41,.03)),.03,M('#111111'));b.ball(h+V((.15,-.41,.03)),.03,M('#111111'))
    b.cone(h+V((0,-.34,-.02)),h+V((0,-.55,-.08)),.07,.02,S);b.cone((0,0,.4),(0,0,.72),.36,.29,M('#7a4a2c',0,.9));b.limb((-.27,-.14,1.08),(.24,-.24,.74),.06,.06,M('#5a3320'))
    D=D.normalized();b.cone(R-D*.2,R+D*.75,.05,.13,M(WOOD));
    for i in range(5):a=i*1.3;q=D.to_track_quat('Z','Y')@V((math.cos(a),math.sin(a),0));p=R+D*(.4+.07*i);b.cone(p,p+q*.22,.035,0,STEEL(),seg=8)
def wolf(b,pose,c1='#6b6472',c2='#3f3a48',eye='#ffcc33',em=2):
    S=M(c1,0,.9);K=M(c2,0,.9);hit=pose in('hit','rec')
    piv(b,PV(pose,-.22));b.ball((0,.15,.72),(.34,.62,.34),S);b.ball((0,-.25,.85),(.36,.36,.38),K)
    for i in range(9):b.cone((.14*math.sin(i*2.1),-.45+i*.13,1.05-.02*i),(.18*math.sin(i*2.1),-.3+i*.13,1.32-.03*i),.12,0,K,seg=6)
    h=V((0,-.68,1.12));b.ball(h,(.3,.32,.28),S);b.cone(h+V((0,-.2,-.05)),h+V((0,-.58,-.1)),.18,.09,S);b.ball(h+V((0,-.6,-.06)),.07,M('#141016'))
    op=.22 if hit else .08;b.cone(h+V((0,-.15,-.15)),h+V((0,-.48,-.14-op)),.13,.06,S)
    for x in(-.07,.07):b.cone(h+V((x,-.5,-.13)),h+V((x,-.52,-.28)),.035,0,M(BONE),seg=8)
    for x in(-1,1):b.cone(h+V((x*.17,.05,.18)),h+V((x*.24,.1,.5)),.11,.0,K,seg=8)
    eyes(b,h,.3,eye,.13,.055,em,.07,-.85)
    for x,y,f in((-.22,-.4,-.35),(.22,-.4,-.25),(-.22,.5,.2),(.22,.5,.2)):b.limb((x,y,.6),(x,y+QF(pose,f,x,y),.12),.13,.08,S);b.ball((x,y+QF(pose,f,x,y)-.06,.09),(.1,.15,.08),K)
    b.path([(0,.7,.85),(0,.95,1.0),(0,1.15,.95)],.12,.05,K)
def ogre(b,pose):
    b.root.scale=(1.35,)*3;R,L,D,S=biped(b,'#8f9c4a',pose,fat=1.5,arm=.17,hand=.17);b.ball((0,-.12,.8),(.46,.4,.42),M('#a9b263',0,.65));h=V((0,-.15,1.46));b.ball(h,(.32,.3,.3),S);eyes(b,h,.3,'#ffd23a',.12,.06,1.5)
    b.ball(h+V((0,-.22,-.16)),(.26,.15,.12),S)
    for x in(-1,1):b.cone(h+V((x*.16,-.3,-.16)),h+V((x*.2,-.4,.06)),.055,.005,M(BONE),seg=10);b.cone(h+V((x*.28,0,0)),h+V((x*.5,.05,.08)),.08,.01,S,seg=10);b.ball((x*.52,0,1.12),(.26,.26,.2),M('#59402c',0,.9))
    for x in(-1,1):
        for i in range(3):b.cone((x*(.4+.12*i),-.05,1.25),(x*(.42+.17*i),-.08,1.55-.07*i),.07,0,M(BONE),seg=8)
    for i in range(8):a=i*math.pi/4;b.cone(h+V((.22*math.cos(a),.22*math.sin(a),.24)),h+V((.25*math.cos(a),.25*math.sin(a),.46)),.07,.0,GOLD(),seg=6)
    b.tor(h+V((0,0,.24)),.23,.045,GOLD());b.cone((0,0,.35),(0,0,.66),.5,.46,M('#6b3b24',0,.9));b.ball((0,-.5,.62),.13,M(BONE))
    D=D.normalized();b.cone(R-D*.25,R+D*.95,.07,.2,M('#5a3a22'))
    for i in range(8):a=i*1.9;q=D.to_track_quat('Z','Y')@V((math.cos(a),math.sin(a),0));p=R+D*(.5+.055*i);b.cone(p,p+q*.34,.05,0,STEEL(),seg=8)
def skull(b,h,r,em='#6fe3ff',e=6):
    S=M(BONE,0,.6);b.ball(h,(r,r*.95,r*.92),S);b.box(h+V((0,-r*.55,-r*.75)),(r*1.0,r*.7,r*.5),S,bev=.05)
    for x in(-1,1):b.ball(h+V((x*r*.38,-r*.82,0)),(r*.26,r*.16,r*.28),M('#120c14'));b.ball(h+V((x*r*.38,-r*.95,0)),r*.11,M(em,0,.3,e))
    b.cone(h+V((0,-r*.9,-r*.18)),h+V((0,-r*.97,-r*.36)),r*.02,r*.1,M('#120c14'),seg=6)
    for i in range(4):b.box(h+V(((i-1.5)*r*.22,-r*.9,-r*.72)),(r*.04,r*.06,r*.32),M('#120c14'),bev=0)
def bonebody(b,pose):
    S=M(BONE,0,.6);R,L,D=arms3(pose);hit=pose in('hit','rec')
    for x,y in((-.16,LY(pose,0,-.2)),(.16,LY(pose,1,.15))):b.limb((x,0,.5),(x*1.2,y,.1),.055,.05,S);b.ball((x,y*.5,.3),.07,S);b.ball((x*1.2,y-.07,.07),(.1,.16,.06),S)
    piv(b,PV(pose,.25));b.ball((0,0,.52),(.22,.15,.12),S);b.cone((0,.03,.5),(0,.03,1.15),.05,.05,S)
    for z,r in((.74,.2),(.86,.24),(.98,.25),(1.08,.2)):b.tor((0,0,z),r,.033,S,sc=(1,.75,1))
    for s,H in((V((-.3,0,1.1)),R),(V((.3,0,1.1)),L)):
        e=(s+H)/2+V((.12*(1 if s.x>0 else -1),.05,-.1));b.ball(s,.1,S);b.limb(s,e,.05,.045,S);b.limb(e,H,.045,.04,S);b.ball(H,.085,S)
    return R,L,D
def skeleton(b,pose):
    R,L,D=bonebody(b,pose);skull(b,V((0,-.04,1.5)),.36,'#ff7a3a');sword(b,R,D,.8,M('#7d7468',.7,.6));b.shell((0,-.04,1.53),.39,M('#6d5a48',.7,.6),lambda v:v.z>.25);b.tor((0,-.04,1.63),.38,.035,M('#8a6a3a',.8,.4));shield(b,L+V((0,-.14,0)),'round')
def robeghost(b,pose,c,glow,h=1.45,crown=False):
    hit=pose in('hit','rec');C=M(c,0,.8);piv(b,PV(pose,.3));b.cone((0,0,.35),(0,0,1.1),.42,.25,C,40);b.ball((0,0,1.05),(.36,.28,.25),C)
    for i in range(10):a=i*math.pi/5;b.cone((.34*math.cos(a),.34*math.sin(a),.42),(.4*math.cos(a),.4*math.sin(a),.05+.12*(i%2)),.13,0,C,seg=8)
    R,L,D=arms3(pose)
    for s,H in((V((-.3,0,1.1)),R),(V((.3,0,1.1)),L)):
        b.limb(s,H,.11,.17,C)
        for i in(-1,0,1):b.cone(H,H+V((i*.08,-.3,-.04)),.035,.005,M(glow,0,.4,1.2),seg=6)
    H=V((0,-.02,h));b.shell(H,.42,C,lambda v:v.z>-.8 and(v.y>-.5 or v.z>.7));b.cone(H+V((0,.25,.25)),H+V((0,.6,.3)),.24,.02,C);b.ball(H,(.33,.3,.33),M('#08060c',0,1))
    eyes(b,H,.33,glow,.13,.065,8,.02,-1.02);return R,L,D,H
def wraith(b,pose):robeghost(b,pose,'#3b4a6b','#7de8ff')
def lich(b,pose):
    b.root.scale=(1.3,)*3;C=M('#3a1f55',0,.75);hit=pose in('hit','rec');piv(b,PV(pose,.18));b.cone((0,0,.05),(0,0,1.05),.52,.27,C,40);b.tor((0,0,.08),.51,.04,GOLD());b.ball((0,0,1.0),(.36,.28,.3),C);b.box((0,-.39,.52),(.18,.05,.9),GOLD(),rot=(-.24,0,0))
    R,L,D=arms3(pose);D=V((0,-.15,1)) if not hit else V((0,-.6,1))
    for s,H in((V((-.34,0,1.1)),R),(V((.34,0,1.1)),L)):b.limb(s,H,.12,.17,C);b.ball(H,.09,M(BONE))
    for x in(-1,1):
        b.ball((x*.42,0,1.16),(.22,.2,.15),GOLD())
        for i in range(3):b.cone((x*(.36+.1*i),0,1.2),(x*(.46+.16*i),.04,1.55-.1*i),.06,0,M(BONE),seg=8)
    h=V((0,-.06,1.52));skull(b,h,.34,'#8dff5a',9);b.shell(h+V((0,.03,0)),.4,C,lambda v:v.z>-.8 and v.y>.0)
    b.tor(h+V((0,0,.25)),.29,.04,GOLD())
    for i in range(8):a=i*math.pi/4;b.cone(h+V((.28*math.cos(a),.28*math.sin(a),.25)),h+V((.33*math.cos(a),.33*math.sin(a),.56)),.06,0,GOLD(),seg=6)
    staff(b,R,D,'#8dff5a','dark',8 if hit else 3);b.ico(L+V((0,-.1,.32)),.16,M('#8dff5a',0,.3,10 if hit else 3))
def spider(b,pose,c='#4a3b52',c2='#b03a52',big=1,crown=False):
    b.root.scale=(big,)*3;S=M(c,0,.6);K=M(c2,0,.5);hit=pose in('hit','rec');z=.55
    piv(b,PV(pose,-.3));b.ball((0,.55,z+.25),(.52,.6,.48),S);b.ball((0,-.1,z),(.33,.36,.28),S)
    for i in range(4):b.ball((0,.25+i*.2,z+.68+(.05 if i in(1,2) else -.03)-(i==3)*.1),(.16-.02*i,.1,.06),K)
    h=V((0,-.45,z+.05));b.ball(h,(.28,.25,.24),S)
    for x,zz,r in((.09,.06,.075),(.2,.1,.05),(.1,.18,.045)):
        for s in(-1,1):b.ball(h+V((s*x,-.2+abs(x)*.3,zz)),r,M('#ff4a4a',0,.1,2.5))
    for s in(-1,1):b.cone(h+V((s*.09,-.2,-.1)),h+V((s*.07,-.36,-.34)),.065,0,M(BONE),seg=10)
    for s in(-1,1):
        for i in range(4):
            y=-.28+i*.2;ry=-.75+i*.5;up=1.15-.06*i;lift=(.55 if (hit or pose=='wind') and i==0 else .2 if pose[:4]=='walk' and (pose=='walkA')==((i+(s>0))%2==0) else 0)
            b.path([(s*.25,y,z),(s*.7,y+ry*.45,up+lift*.4),(s*1.15,y+ry*1.0-(.3 if lift else 0),.03+lift*1.5)],.085,.025,S);b.ball((s*.7,y+ry*.45,up+lift*.4),.09,K)
    if crown:
        for i in range(7):a=math.pi*i/6;b.cone(h+V((.22*math.cos(a),.02,.15)),h+V((.42*math.cos(a),.1,.45+.22*math.sin(a))),.055,0,GOLD(),seg=6)
def shroom(b,pose):
    hit=pose in('hit','rec');S=M('#e9d9b8',0,.8);piv(b,PV(pose,.25));b.cone((0,0,.08),(0,0,.95),.36,.28,S);b.ball((0,0,.14),(.37,.35,.15),S);b.ball((0,0,1.02),(.72,.7,.42),M('#7c3fa0',0,.5));b.cone((0,0,.8),(0,0,.98),.4,.7,M('#d9b7e0',0,.8),36)
    for i in range(11):
        a=i*2.4;r=.15+.05*i;b.ball((r*math.cos(a),r*math.sin(a),1.02+.42*math.sqrt(max(0,1-(r/.7)**2))),(.09,.09,.05),M('#9dffcf',0,.4,1.5))
    eyes(b,V((0,0,.55)),.36,'#16121a',.14,.06);b.ball((0,-.33,.4),(.1,.06,.06),M('#3a1a2a'))
    R,L,D=arms3(pose)
    for s,H in((V((-.28,0,.6)),R+V((0,0,-.15))),(V((.28,0,.6)),L+V((0,0,-.15)))):b.limb(s,H,.09,.12,S)
def golem(b,pose,c='#8fd3f2',eye='#ffffff'):
    hit=pose in('hit','rec');I=M(c,.1,.15);J=M('#5aa7dc',.1,.15);R,L,D=arms3(pose);random.seed(4)
    for x,y in((-.24,LY(pose,0,-.2)),(.24,LY(pose,1,.15))):b.ico((x,y*.5,.36),(.17,.17,.24),J);b.ico((x,y,.14),(.2,.25,.15),I)
    piv(b,PV(pose,.25));b.ico((0,0,.92),(.46,.36,.42),I,(.2,.3,.1));b.ico((0,.05,.62),(.3,.25,.2),J)
    for s,H in((V((-.5,0,1.12)),R),(V((.5,0,1.12)),L)):
        b.ico(s,.25,I,(.4,.2,0));b.ico((s+H)/2+V((.1*(1 if s.x>0 else -1),0,-.05)),(.15,.15,.2),J);b.ico(H,(.23,.23,.23),I,(.2,.5,.1))
        for i in range(3):b.cone(s,s+V(((1 if s.x>0 else -1)*(.12+.1*i),.08,.48-.1*i)),.09,0,M('#d9f4ff',0,.1),seg=5,smooth=False)
    h=V((0,-.1,1.42));b.ico(h,(.28,.27,.25),I,(.1,.2,.4));eyes(b,h,.27,eye,.1,.05,9,.02,-.9)
    for i in range(5):b.cone(h+V(((i-2)*.09,.05,.15)),h+V(((i-2)*.15,.12,.5-.06*abs(i-2))),.08,0,M('#d9f4ff',0,.1),seg=5,smooth=False)
def frostwolf(b,pose):wolf(b,pose,'#dbe8f5','#8fb2d8','#59c2ff',5)
def giant(b,pose):
    b.root.scale=(1.4,)*3;R,L,D,S=biped(b,'#7ea6cf',pose,fat=1.25,arm=.15,hand=.15);F=M('#e8edf2',0,.95);b.cone((0,0,.36),(0,0,.68),.44,.4,M('#4a5f82',0,.9));b.tor((0,0,.68),.4,.06,M('#3d2f2a'));b.ball((0,-.4,.68),.1,GOLD())
    for x in(-1,1):
        for i in range(8):a=i*.8;b.cone((x*.4,0,1.15),(x*.5+.24*math.cos(a),.24*math.sin(a),1.08),.17,0,F,seg=8)
    h=V((0,-.1,1.45));b.ball(h,(.32,.3,.32),S);eyes(b,h,.3,'#c8f4ff',.12,.055,7)
    b.ball(h+V((0,-.18,-.22)),(.25,.17,.16),F);b.cone(h+V((0,-.2,-.25)),h+V((0,-.34,-.75)),.22,.03,F)
    b.shell(h+V((0,0,.03)),.35,M('#8a97a8',.85,.35),lambda v:v.z>.15);b.tor(h+V((0,0,.1)),.345,.04,GOLD())
    for x in(-1,1):b.path([h+V((x*.3,0,.2)),h+V((x*.55,-.02,.3)),h+V((x*.62,-.06,.6))],.09,.015,M(BONE))
    D=D.normalized();b.cone(R-D*.5,R+D*1.0,.05,.05,M('#4a3a30'));q=D.cross(V((1,0,0)))
    for s in(1,-1):b.cone(R+D*.8,R+D*.8+q*.5*s,.1,.02,M('#bfeaff',.1,.1),seg=5,smooth=False);b.cone(R+D*.8+q*.2*s,R+D*(1.1)+q*.45*s,.12,0,M('#bfeaff',.1,.1),seg=5,smooth=False)
def wings(b,c,bone,span,z,y,flap=0):
    for s in(-1,1):
        A=V((s*.2,y,z));T=V((s*span*.75,y+.35,z+span*.75+flap));E=[V((s*span*1.35,y+.3,z+.35*span+flap)),V((s*span*1.1,y+.25,z-.2*span)),V((s*span*.6,y+.2,z-.4*span))]
        b.path([A,T],.07,.04,bone)
        for e in E:b.path([T,e],.04,.012,bone)
        P=[T]+E+[A+V((0,0,-.35))]
        rows=[[A.lerp(p,t) for p in([T.lerp(E[0],0),E[0],E[0].lerp(E[1],.5).lerp(T,.25),E[1],E[1].lerp(E[2],.5).lerp(T,.2),E[2],A+V((0,0,-.35))])] for t in(.05,.4,.75,1)]
        b.sheet(rows,c,.02)
def imp(b,pose):
    b.root.location=(0,0,.25);R,L,D,S=biped(b,'#d9432f',pose);h=V((0,-.05,1.42));b.ball(h,(.36,.34,.33),S);eyes(b,h,.35,'#ffe14a',.14,.08,3);b.box(h+V((0,-.33,-.14)),(.26,.04,.05),M('#2a0c0c'),bev=.02)
    for x in(-1,1):b.path([h+V((x*.16,-.1,.26)),h+V((x*.28,-.1,.5)),h+V((x*.2,-.12,.68))],.08,.015,M('#2a1a1c'));b.cone(h+V((x*.3,0,0)),h+V((x*.62,.08,.14)),.09,0,S,seg=10)
    wings(b,M('#8a1f26',0,.7),M('#5a1218'),.62,1.0,.22,FL(pose));b.path([(0,.25,.5),(0,.6,.3),(.1,.85,.5)],.06,.03,S);b.cone((.1,.85,.5),(.12,.92,.72),.09,0,S,seg=6)
    b.ball(R+V((0,-.05,.2)),(.15,.15,.2),M('#ffb02e',0,.4,7));b.cone(R+V((0,-.05,.28)),R+V((0,-.02,.6)),.12,0,M('#ff6a1e',0,.4,5))
def slime(b,pose):
    hit=pose in('hit','rec');s=(.72,.7,.5) if not hit else (.6,.75,.68);C=M('#3a1a18',.0,.7);G=M('#ff7a1e',0,.3,4);b.ball((0,-.1*hit,.45*(s[2]/.5)),s,G);random.seed(3)
    for i in range(26):
        a=random.uniform(0,6.28);u=random.uniform(-.1,.95);q=math.sqrt(1-u*u);b.ico((s[0]*q*math.cos(a),s[1]*q*math.sin(a)-.1*hit,s[2]*.9+s[2]*u),random.uniform(.1,.2),C,(a,u,a))
    h=V((0,-.1*hit,s[2]));
    for x in(-.2,.2):b.ball(h+V((x,-s[1]*.97,.08)),(.11,.07,.14),M('#fff3b0',0,.3,6));b.ball(h+V((x,-s[1]*1.06,.07)),(.04,.03,.08),M('#1a0a08'))
def demon(b,pose):
    b.root.scale=(1.35,)*3;R,L,D,S=biped(b,'#8e1f22',pose,fat=1.3,arm=.16,hand=.16);b.box((-.16,-.3,1.0),(.28,.08,.2),S,rot=(-.15,0,.1),bev=.04);b.box((.16,-.3,1.0),(.28,.08,.2),S,rot=(-.15,0,-.1),bev=.04);b.cone((0,0,.36),(0,0,.66),.44,.4,DARK());b.ball((0,-.4,.62),.11,M('#ffb02e',0,.3,5))
    for x in(-1,1):
        b.ball((x*.47,0,1.15),(.25,.24,.19),DARK())
        for i in range(3):b.cone((x*(.4+.1*i),0,1.25),(x*(.5+.17*i),.02,1.6-.08*i),.07,0,M('#1d1518'),seg=8)
    h=V((0,-.12,1.5));b.ball(h,(.3,.28,.31),S);eyes(b,h,.29,'#ffd23a',.11,.055,9);b.ball(h+V((0,-.2,-.17)),(.18,.14,.12),S)
    for x in(-1,1):b.path([h+V((x*.2,0,.2)),h+V((x*.5,.02,.28)),h+V((x*.66,-.04,.55)),h+V((x*.55,-.12,.82))],.11,.015,M('#1d1518'));b.cone(h+V((x*.08,-.3,-.18)),h+V((x*.09,-.33,-.32)),.03,0,M(BONE),seg=8)
    wings(b,M('#4a0f16',0,.7),M('#2a0a0e'),.85,1.1,.3,FL(pose));sword(b,R,D,1.15,M('#ff8a2a',0,.4,3.5),.16)
def kobold(b,pose):
    R,L,D,S=biped(b,'#3f9b86',pose);b.ball((0,-.1,.82),(.24,.2,.3),M('#e8d59a',0,.7));h=V((0,-.1,1.42));b.ball(h,(.3,.32,.28),S);b.cone(h+V((0,-.15,-.05)),h+V((0,-.55,-.1)),.21,.12,S);b.ball(h+V((0,-.55,-.1)),(.13,.1,.1),S);eyes(b,h,.3,'#ffcf3a',.16,.07,2,.12,-.7)
    for x in(-1,1):b.path([h+V((x*.15,.1,.2)),h+V((x*.22,.32,.36)),h+V((x*.2,.55,.4))],.07,.01,M(BONE))
    for i in range(5):b.cone((0,.22+.03*i,1.15-.17*i),(0,.42+.04*i,1.22-.17*i),.07,0,M('#d9603a'),seg=6)
    b.path([(0,.2,.55),(0,.6,.25),(.1,1,.2),(.2,1.25,.35)],.15,.03,S);D=D.normalized();b.cone(R-D*.6,R+D*.85,.035,.035,M(WOOD));b.cone(R+D*.85,R+D*1.2,.09,0,GOLD(),seg=6,smooth=False)
def mimic(b,pose):
    hit=pose in('hit','rec');W=M('#8a4f26',0,.6);w=1.1;b.box((0,0,.36),(w,.75,.6),W,bev=.05);b.box((0,0,.08),(w+.05,.8,.1),GOLD());b.box((0,0,.62),(w+.05,.8,.08),GOLD())
    for x in(-.45,.45):b.box((x,0,.36),(.1,.8,.62),GOLD())
    a=1.0 if hit else .55;b.box((0,0,.66),(w*.9,.65,.04),M('#4a0f1c'));p=bpy.data.objects.new('u',None);bpy.context.collection.objects.link(p);p.parent=b.root;p.location=(0,.37,.68);p.rotation_euler=(-a,0,0);b.up=p
    b.box((0,-.37,.17),(w,.75,.32),W,bev=.12);b.box((0,-.37,.03),(w+.05,.8,.08),GOLD())
    for x in(-.45,.45):b.box((x,-.37,.17),(.1,.8,.35),GOLD(),bev=.06)
    for i in range(7):b.cone((-.45+.15*i,-.73,0),(-.45+.15*i,-.75,-.2),.06,0,M(BONE),seg=8)
    b.up=b.root
    for i in range(7):b.cone((-.45+.15*i,-.36,.66),(-.45+.15*i,-.38,.86),.06,0,M(BONE),seg=8)
    b.path([(0,0,.7),(.05,-.45,.78),(.12,-.7,.6),(.2,-.95 if hit else -.8,.35 if not hit else .7)],.14,.09,M('#e0506e',0,.35))
    for x in(-.2,.2):b.ball((x,.05,.92),.13,M('#ffe14a',0,.2,1.5));b.ball((x,-.06,.92),.055,M('#16121a'))
def dragon(b,pose,c='#c03a2b',belly='#f0c476'):
    b.root.scale=(1.35,)*3;hit=pose in('hit','rec');S=M(c,.1,.45);Y=M(belly,0,.6);b.ball((0,.25,.75),(.5,.72,.5),S);b.ball((0,-.05,.75),(.38,.52,.42),Y)
    for x,y in((-.4,-.15),(.4,-.15),(-.45,.6),(.45,.6)):
        b.limb((x*.8,y,.6),(x*1.1,y-.05,.15),.2,.13,S);b.ball((x*1.1,y-.12,.1),(.17,.22,.11),S)
        for i in(-1,0,1):b.cone((x*1.1+i*.09,y-.26,.09),(x*1.1+i*.1,y-.42,.04),.045,0,M(BONE),seg=8)
    N=[V((0,-.2,1.0)),V((0,-.42,1.35)),V((0,-.4,1.7)),V((0,-.5,1.95))] if not hit else [V((0,-.25,1.0)),V((0,-.6,1.2)),V((0,-.85,1.3)),V((0,-1.0,1.35))]
    b.path(N,.3,.19,S)
    for i in range(3):b.ball((N[i]+N[i+1])/2+V((0,-.12 if not hit else -.02,-.02 if not hit else -.13)),(.17,.15,.17),Y)
    h=N[-1]+V((0,-.12,.08));b.ball(h,(.28,.32,.25),S);b.cone(h+V((0,-.12,0)),h+V((0,-.6,-.04)),.22,.14,S);b.ball(h+V((0,-.6,-.04)),(.15,.12,.12),S);op=.34 if hit else .06
    b.cone(h+V((0,-.08,-.12)),h+V((0,-.5,-.12-op)),.17,.1,S)
    for x in(-1,1):
        b.path([h+V((x*.15,.1,.15)),h+V((x*.26,.36,.34)),h+V((x*.24,.66,.42))],.09,.01,M(BONE));b.ball(h+V((x*.07,-.7,.04)),.03,M('#2a0c0c'))
        for i in range(3):b.cone(h+V((x*.11,-.35-.12*i,-.1)),h+V((x*.11,-.36-.12*i,-.22)),.035,0,M(BONE),seg=8)
    eyes(b,h,.3,'#ffe14a',.17,.07,4,.12,-.65)
    if hit:
        for i in range(5):b.ball(h+V((.04*math.sin(i*3),-.7-.2*i,-.18-.06*i)),.1+.055*i,M(['#fff0a0','#ffd04a','#ffa02e','#ff7a1e','#f0501a'][i],0,.4,6-i*.7))
    for i in range(6):b.cone((0,.1+i*.2,1.2-.06*i*i*.4),(0,.2+i*.2,1.48-.07*i*i*.4),.1,0,Y,seg=6)
    b.path([(0,.85,.7),(.15,1.3,.45),(.5,1.6,.35),(.9,1.6,.55)],.3,.05,S);b.cone((.9,1.6,.55),(1.1,1.55,.8),.15,0,Y,seg=4);wings(b,M('#e07a3a' if c=='#c03a2b' else '#5a3a8a',0,.6),S,1.05,1.05,.35,FL(pose))
def hollow(b,pose):
    b.root.scale=(1.4,)*3;K=M('#22242f',.8,.35);hit=pose in('hit','rec');G='#b06bff';R,L,D=arms3(pose)
    for x,y in((-.22,LY(pose,0,-.2)),(.22,LY(pose,1,.15))):b.limb((x,0,.55),(x,y,.14),.17,.14,K);b.ball((x,y-.08,.1),(.17,.25,.12),K);b.cone((x,y*.5-.12,.34),(x,y*.5-.2,.6),.1,0,K,seg=6)
    piv(b,PV(pose,.25));b.ball((0,0,.92),(.4,.3,.42),K);b.cone((0,0,.4),(0,0,.7),.42,.34,K);b.ico((0,-.3,.98),.11,M(G,0,.2,8));b.tor((0,0,.7),.34,.04,M(G,0,.3,2))
    b.sheet([[(x*w,.28+k*(.3 if hit else .1),z+.06*math.sin(x*20)) for x in(-.4,-.2,0,.2,.4)] for w,k,z in((1,0,1.25),(1.4,1,.85),(1.8,2,.45),(2.1,3,.08))],M('#4a1f7a',0,.8))
    for s,H in((V((-.45,0,1.14)),R),(V((.45,0,1.14)),L)):
        e=(s+H)/2+V((.12*(1 if s.x>0 else -1),.05,-.1));b.limb(s,e,.14,.13,K);b.limb(e,H,.13,.12,K);b.ball(H,.14,K);b.ball(s,(.27,.26,.2),K);sg=1 if s.x>0 else -1
        for i in range(3):b.cone(s+V((sg*.08*i,0,.1)),s+V((sg*(.1+.17*i),.04,.55-.1*i)),.08,0,K,seg=6)
    h=V((0,-.05,1.55));b.shell(h,.36,K,lambda v:v.y>-.75 or v.z>.35);b.ball(h,(.31,.3,.31),M('#05040a',0,1));eyes(b,h,.31,G,.12,.06,12,0,-1.02);b.tor(h+V((0,0,.2)),.35,.045,GOLD())
    for i in range(9):a=i*math.pi/4.5;b.cone(h+V((.34*math.cos(a),.34*math.sin(a),.2)),h+V((.42*math.cos(a),.42*math.sin(a),.62 if i%2==0 else .45)),.065,0,GOLD(),seg=6)
    sword(b,R,D,1.35,M('#9a5cff',0,.3,2.5),.19)
MON=dict(goblin=goblin,warg=wolf,ogre=ogre,skeleton=skeleton,wraith=wraith,lich=lich,spider=spider,shroom=shroom,broodqueen=lambda b,p:spider(b,p,'#2d2238','#ff5a7a',1.6,True),golem=golem,frostwolf=frostwolf,giant=giant,imp=imp,slime=slime,demon=demon,kobold=kobold,mimic=mimic,dragon=dragon,hollow=hollow,voiddragon=lambda b,p:dragon(b,p,'#2a2440','#9a6bff'))
BOSS={'ogre','lich','broodqueen','giant','demon','dragon','hollow','voiddragon'}
def mon(n,p,yaw=-48):
    b=B();MON[n](b,p);b.root.rotation_euler=(0,0,math.radians(yaw));return b

# ---- new enemies
def shaman(b,pose):
    goblin(b,pose);b.up=b.root;b.cone((0,0,.08),(0,0,1.0),.44,.26,M('#5a2f6e',0,.8),36);b.tor((0,0,.1),.43,.04,GOLD());h=V((0,-.05,1.45))
    for i in range(5):a=(i-2)*.45;b.cone(h+V((.25*math.sin(a),.08,.28)),h+V((.55*math.sin(a),.15,.5+.35*math.cos(a))),.07,.0,M(['#c8372d','#f0c84a','#2aa39a','#f0c84a','#c8372d'][i],0,.8),seg=8)
    R_,L,D=arms3(pose);b.ball(L+V((0,-.12,.22)),.17,M('#8dff5a',0,.3,8 if pose in('hit','rec') else 4))
def bomber(b,pose):
    goblin(b,pose);b.up=b.root;h=V((0,-.05,1.45));b.shell(h,.4,M('#8a5a35',0,.7),lambda v:v.z>.15);b.tor(h+V((0,0,.08)),.39,.05,M('#3d2416'))
    c=V((0,-.15,2.15)) if pose not in('hit','rec') else V((0,-.85,1.45));b.ball(c,.4,M('#23232b',.5,.35));b.cone(c+V((0,0,.36)),c+V((.05,0,.56)),.05,.04,M('#d8c090'));b.ico(c+V((.06,0,.62)),.12,M('#ffb02e',0,.3,9))
def barcher(b,pose):
    R_,L,D=bonebody(b,pose);h=V((0,-.04,1.5));skull(b,h,.36,'#6fe3ff');b.shell(h+V((0,.03,.0)),.42,M('#4a5a6b',0,.8),lambda v:v.z>-.7 and(v.y>-.2 or v.z>.6));bow(b,L+V((0,-.1,.1)),(0,0,1),(0,-1,0),R_+V((.1,.35,.2)) if pose not in('hit','rec') else None)
def ghoul(b,pose):
    R_,L,D,S=biped(b,'#a9b59a',pose,fat=.85,arm=.08,hand=.1);h=V((0,-.15,1.4));b.ball(h,(.33,.32,.34),S);eyes(b,h,.32,'#ff4a4a',.13,.07,3);b.box(h+V((0,-.29,-.16)),(.24,.08,.1),M('#3a0f14'),bev=.02)
    for x in(-.08,0,.08):b.cone(h+V((x,-.33,-.12)),h+V((x,-.35,-.22)),.03,0,M(BONE),seg=6)
    for H_ in(R_,L):
        for i in(-1,0,1):b.cone(H_,H_+V((i*.07,-.28,-.05)),.035,.0,M(BONE),seg=6)
    b.cone((0,0,.42),(0,0,.68),.3,.24,M('#5a4a3a',0,.95))
def treant(b,pose):
    b.root.scale=(1.2,)*3;W=M('#5f4330',0,.95);hit=pose in('hit','rec');R_,L,D=arms3(pose)
    for x,y in((-.25,LY(pose,0,-.2)),(.25,LY(pose,1,.12))):b.cone((x,y,0),(x*.7,0,.6),.22,.17,W);[b.cone((x,y,.1),(x+.3*math.cos(a),y+.3*math.sin(a),.02),.08,.02,W) for a in(0,1.6,3.1,4.6)]
    b.cone((0,0,.45),(0,0,1.45),.36,.28,W)
    for s,H_ in((V((-.28,0,1.15)),R_),(V((.28,0,1.15)),L)):
        b.path([s,(s+H_)/2+V((.2*(1 if s.x>0 else -1),0,.1)),H_],.12,.09,W)
        for i in(-1,0,1):b.cone(H_,H_+V((i*.14,-.26,.08)),.06,.01,W,seg=6)
    eyes(b,V((0,0,1.12)),.33,'#ffd23a',.13,.075,4);b.box((0,-.31,.88),(.26,.06,.08),M('#1d120c'),bev=.02);random.seed(2)
    for i in range(16):a=i*2.4;r=.12+.028*i;b.ico((r*math.cos(a),r*math.sin(a),1.62+.22*math.cos(i)),random.uniform(.17,.26),M(['#4f8a3a','#6da043','#3f7334'][i%3],0,.8),(a,i,0))
def sprite_(b,pose):
    b.root.location=(0,0,.45);I=M('#bfeaff',.05,.1);hit=pose in('hit','rec');b.ico((0,0,.75),(.3,.28,.36),I,(.2,.3,0));h=V((0,-.03,.8));eyes(b,h,.3,'#1a3a6a',.12,.065,0,.04,-.9)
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
    p=R_+V((0,.3,.55)) if pose not in('hit','rec') else R_+V((0,-.5,.2));b.path([R_,(R_+p)/2+V((.08,0,.05)),p],.025,.025,M('#5a3320'));b.ico(p,.13,M('#8a8a94'))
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
    b.root.location=(0,0,.35);hit=pose in('hit','rec');K=M('#2a1f4a',0,.5);b.ball((0,0,.85),.42,K);b.ball((0,-.28,.88),(.26,.18,.26),M('#f3e8ff',0,.2,.5));b.ball((0,-.43,.88),(.13,.07,.16),M('#8a2aff',0,.2,5));random.seed(5)
    for i in range(8):a=i*math.pi/4;p=V((.36*math.cos(a),.1,.75+.3*math.sin(a)-.1));b.path([p,p+V((.22*math.cos(a),.1,.2*math.sin(a)-.15)),p+V((.3*math.cos(a+.5),-.25 if hit else .15,.25*math.sin(a)-.4))],.08,.015,K)
NEW=dict(shaman=shaman,bomber=bomber,barcher=barcher,ghoul=ghoul,treant=treant,icesprite=sprite_,hound=hound,cultist=cultist,slinger=slinger,goldgolem=goldgolem,drakeling=drakeling,shade=shade,voidling=voidling)
