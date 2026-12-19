import sys,os;sys.path.insert(0,'/home/claude/art');import ik as IK;sys.path.insert(0,'/home/claude/art')
import body as BD
from body import *
import heroes
ARM=dict(knight='plate',paladin='plate',warden='plate',cleric='plate',barbarian='leather',rogue='leather',ranger='leather',bard='leather',monk='leather',artificer='leather',druid='leather',wizard='robe',warlock='robe',sorcerer='robe')
for l in os.popen("node -e \"const e=require('/home/claude/game/engine.js');for(const c of e.CK)console.log(c,e.CLS[c].arm)\"").read().split('\n'):
    if l:ARM[l.split()[0]]=l.split()[1]
# steel, trim, gem, wood, cloth   by rarity
TR=[None,dict(st='#9fc4a6',tr='#b5712e',gm='#4fe07a',wd='#4f5a30',cl='#2f6b46',dk='#3f5548'),dict(st='#86b4f2',tr='#dfe9f7',gm='#3fa8ff',wd='#2f4668',cl='#2450a0',dk='#33507c'),
 dict(st='#4a3568',tr='#a070e0',gm='#d070ff',wd='#2a1c38',cl='#4a2475',dk='#2c1f42'),dict(st='#ffd766',tr='#fff0c0',gm='#ff7a22',wd='#8a2a1c',cl='#f3e6c6',dk='#a8741f')]
M0=kit_M=M
def skin_(t):
    """swap the stock steel, gold, wood and shield paint for a rarity's own materials"""
    g=heroes.__dict__;a=G
    if not t:
        s,o,k=(lambda:M0('#b9c2cf',.85,.32)),(lambda:M0('#e3aa3c',.85,.3)),(lambda:M0('#4d5564',.8,.4));w='#7a4a26';m=M0
    else:
        T=TR[t];rs=.22 if t>1 else .34;s,o,k=(lambda:M0(T['st'],.8,rs)),(lambda:M0(T['tr'],.8,.28)),(lambda:M0(T['dk'],.8,.35));w=T['wd']
        mp={'#27519c':T['cl'],'#f2ead8':T['cl'],'#6b4226':T['wd'],'#9c8a4a':T['tr'],'#8a4f24':T['wd'],'#c27a35':T['wd'] if t<4 else '#e8b23a','#5a2f1b':T['dk'],'#7a4a26':T['wd'],'#8a5a35':T['wd'],'#b3261e':T['tr'],'#2a1a35':T['cl'],'#27407f':T['cl'],'#2aa39a':T['cl'],'#6b3f22':T['wd'],'#33252f':T['dk'],'#4a2a5a':T['dk'],'#5a3a22':T['dk'],'#5f7a34':T['tr'],'#c8372d':T['gm']}
        m=lambda c,*q,**kw:M0(mp.get(c,c),*q,**kw)
    for d in(g,a):d.update(STEEL=s,GOLD=o,DARK=k,WOOD=w,M=m)
def mt(t):T=TR[t];return M0(T['st'],.8,.25),M0(T['tr'],.8,.28),M0(T['gm'],0,.2,3.5 if t>2 else 1.5),M0(T['dk'],.7,.35),M0(T['cl'],0,.7)
def ax(d):q=V(d).normalized().to_track_quat('Z','Y');return q@V((1,0,0)),q@V((0,1,0))
def blade(b,h,d,L,w,t):
    h=V(h);d=V(d).normalized();S,T_,J,K_,C=mt(t);x,n=ax(d);g=h+d*.12;tip=h+d*(.14+L)
    b.ico(h-d*.2,.075 if L>.5 else .05,J);k=1 if L>.5 else .6
    if t==1:
        for s in(-1,1):b.cone(g+x*s*.15*k,g+x*s*.23*k+d*.16*k,.04*k,.005,T_,seg=8)
        b.box(h+d*(.14+L*.16),(w*1.35,.06,L*.22),T_,dirz=d,bev=.015)
    if t>=2:b.box(h+d*(.14+L*.46),(w*.28,.055,L*.8),J,dirz=d,bev=.008);b.ico(g-n*.05,.07*k,J)
    if t==2:
        for s in(-1,1):
            for i in range(3):b.cone(g+x*s*(.08+.05*i)*k,g+x*s*(.3-.02*i)*k+d*(.02+.11*i)*k,.045*k,.004,T_,seg=8)
    if t==3:
        for s in(-1,1):
            for i in range(4 if L>.5 else 2):p=h+d*(.22+L*(.12+.21*i if L>.5 else .2+.35*i))+x*s*w*.4;b.cone(p,p+x*s*.13*k+d*.12*k,.055*k,0,S,seg=4,smooth=False)
            b.path([g+x*s*.08*k,g+x*s*.26*k,g+x*s*.3*k+d*.2*k],.045*k,.008,K_)
    if t==4:
        b.box(h+d*(.14+L*.42),(w*1.5,.03,L*.8),M0('#ffb52e',.7,.25),dirz=d,bev=.012)
        for s in(-1,1):
            for i in range(4):b.cone(g+x*s*.1*k+d*.02*i,g+x*s*(.36-.05*i)*k+d*(.04+.12*i)*k,.045*k,.004,T_,seg=8)
            for i in range(3 if L>.5 else 2):p=h+d*(.2+L*(.35+.22*i))+x*s*w*.6;b.cone(p,p+x*s*.09*k+d*.2*k,.05*k,0,M0(['#ff8a22','#ffd35a'][i%2],0,.3,5),seg=6)
        b.cone(tip,tip+d*.26*k,w*.5,0,M0('#ffd35a',0,.3,5),seg=8)
def head(b,p,d,r,t):
    """ornament around the business end of hammers, staves, spears and the like"""
    p=V(p);d=V(d).normalized();S,T_,J,K_,C=mt(t);x,n=ax(d);U=lambda a:x*math.cos(a)+n*math.sin(a)
    if t==1:
        b.tor(p-d*r*.95,r*.55,r*.14,T_,dirz=d)
        for i in range(4):b.ico(p-d*r*.95+U(i*1.571+.5)*r*.62,r*.2,J)
    if t==2:
        for i in range(4):u=U(i*1.571+.78);b.cone(p+u*r*.55-d*r*.5,p+u*r*1.35+d*r*.95,r*.24,.004,S,seg=6,smooth=False)
        b.ico(p+d*r*1.6,r*.34,J);b.tor(p-d*r*.95,r*.5,r*.1,T_,dirz=d)
    if t==3:
        for i in range(5):u=U(i*1.257);b.path([p+u*r*.5-d*r*.4,p+u*r*1.4,p+u*r*1.5+d*r*1.1],r*.2,.006,K_);b.ico(p+u*r*.75-d*r*.7,r*.16,J)
        b.tor(p-d*r*.8,r*.75,r*.08,J,dirz=d)
    if t==4:
        c=p+d*r*.3;b.tor(c,r*1.45,r*.12,T_,dirz=(0,-1,.2))
        for i in range(8):a=i*math.pi/4;u=V((math.cos(a),0,math.sin(a)));b.cone(c+u*r*1.5,c+u*r*(2.25 if i%2==0 else 1.9),r*.2,0,M0(['#ffb52e','#ff7a22'][i%2],0,.3,4),seg=6)
        b.ico(p+d*r*1.3,r*.36,J);b.tor(p-d*r*.95,r*.55,r*.14,T_,dirz=d)
def shieldx(b,c,t,tower):
    c=V(c);S,T_,J,K_,C=mt(t);W=.31 if tower else .38;H=.41 if tower else .38;b.ico(c+V((0,-.1,.06 if tower else 0)),.1+.015*t,J)
    if t==1:
        for x in(-1,1):
            for z in(-1,1):b.ball(c+V((x*W*.75,-.06,z*H*.75)),.045,T_)
    if t==2:
        for x in(-1,1):
            for i in range(3):b.cone(c+V((x*W*.8,-.03,H*(.2+.25*i))),c+V((x*(W+.22-.04*i),.0,H*(.5+.38*i))),.07,.005,T_,seg=8)
    if t==3:
        for i in range(8):a=i*math.pi/4+.39;b.cone(c+V((W*math.cos(a),0,H*math.sin(a))),c+V(((W+.2)*math.cos(a),-.06,(H+.2)*math.sin(a))),.07,0,K_,seg=6)
    if t==4:
        for i in range(12):a=i*math.pi/6;b.cone(c+V((W*.95*math.cos(a),-.02,H*.95*math.sin(a))),c+V(((W+(.24 if i%2==0 else .14))*math.cos(a),-.02,(H+(.24 if i%2==0 else .14))*math.sin(a))),.075,0,M0(['#ffb52e','#fff0c0'][i%2],.6,.25),seg=6)
        b.tor(c+V((0,-.07,0)),.2,.03,T_,(math.pi/2,0,0))
def bookx(b,c,t):
    S,T_,J,K_,C=mt(t);c=V(c);b.ico(c+V((0,-.1,-.16)),.055+.01*t,J)
    if t>1:
        for i in range(2+t):a=i*1.4+t;b.ico(c+V((.28*math.cos(a),-.12,.3+.1*math.sin(a*2))),.045,J)
def weap(cls,w,P,t):
    """the weapon and whatever is in the other hand, posed exactly as the body holds it"""
    b=rig(P);skin_(t);R=V(P['r']);L=V(P['l']);D=V(P['d']);dn=D.normalized();LD=V(P.get('ld') or D);hid=P.get('hide')
    if w=='axe' and t:
        pass
    G['arms'](b,cls,w,P,R,L,D);skin_(0)
    if not t:
        return b
    if w=='sword' and not hid:blade(b,R,dn,.95 if cls!='rogue' else 1.0,.11 if cls!='rogue' else .07,t)
    if w=='greatsword' and cls=='warlock':
        S,T_,J,K_,C=mt(t);e,x,n=heroes.slabq(dn);b.ico(R-dn*.29,.085,J);b.ico(R+dn*.15-n*.07,.07,J)
        for s in(-1,1):
            for i in range(1+t):p=R+dn*.15+x*s*(.2+.05*i);b.cone(p,p+x*s*(.16-.02*i)+dn*(.04+.12*i),.045,.004,T_,seg=8)
        if t>1:
            for s in(-1,1):b.box(R+dn*.95+x*s*.19,(.05,.06,.66),T_,rot=e,bev=.012)
        if t>2:
            for s in(-1,1):
                for i in range(4):p=R+dn*(.5+.22*i)+x*s*.19;b.cone(p,p+x*s*.12+dn*.13,.05,0,S,seg=4,smooth=False)
    elif w=='greatsword':blade(b,R,dn,1.25,.2,t)
    if w=='dagger':blade(b,R,dn,.42,.1,t);blade(b,L,LD,.42,.1,t)
    if w=='hammer' and not hid:head(b,R+dn*.78,dn,.27,t)
    if w=='mace':head(b,R+dn*.62,dn,.22,t)
    if w=='axe':head(b,R+dn*.86,dn,.21,t);b.ico(R+dn*.75+V((0,-.06,0)),.09,mt(t)[2])
    if w=='spear' and not hid:head(b,R+dn*.97,dn,.17,t)
    if w=='staff' and cls=='monk':head(b,R+dn*.84,dn,.12,t);head(b,R-dn*.84,-dn,.12,t)
    elif w=='staff':head(b,R+dn*1.02,dn,.19,t)
    if w=='wand':head(b,R+dn*.55,dn,.12,t)
    if w=='gizmo':
        S,T_,J,K_,C=mt(t);c=L+V((0,-.12,.06));b.tor(c+V((0,-.34,.04)),.16,.03,T_,(math.pi/2,0,0));b.ico(c+V((0,.06,.16)),.07,J)
        if t>=2:
            for x in(-1,1):b.cone(c+V((x*.1,.12,.04)),c+V((x*.26,.34,.16)),.06,.005,T_,seg=8)
        if t==3:
            for i in range(5):a=i*1.257;b.cone(c+V((.15*math.cos(a),-.42,.04+.15*math.sin(a))),c+V((.22*math.cos(a),-.68,.04+.22*math.sin(a))),.045,0,K_,seg=6)
        if t==4:
            b.cone(c+V((0,-.42,.04)),c+V((0,-.62,.04)),.13,.24,S)
            for i in range(8):a=i*.785;b.cone(c+V((.22*math.cos(a),-.6,.04+.22*math.sin(a))),c+V((.32*math.cos(a),-.72,.04+.32*math.sin(a))),.05,0,M0('#ff8a22',0,.3,4),seg=6)
    if w=='lute' or cls=='bard':
        S,T_,J,K_,C=mt(t)
        if w=='lute':c=V(P.get('lu') or (-.12,-.38,.85));d=V(P.get('lud') or (1,-.05,.45)).normalized()
        else:c=V((.05,.36,.95));d=V((.45,.05,.9)).normalized()
        f_=V((0,-1 if w=='lute' else 1,0));b.tor(c+f_*.1,.12,.02,T_,(math.pi/2,0,0));b.ico(c+d*.95,.08,J)
        if t>=2 and w=='lute':
            z=V((0,0,1))
            for s in(-1,1):
                for i in range(t-1):b.cone(c+z*s*.2-d*.08*i,c+z*s*(.46-.05*i)-d*(.1+.14*i),.07,.005,[T_,T_,K_,M0('#ffb52e',.6,.25)][t-1],seg=8)
    if w=='bow':
        S,T_,J,K_,C=mt(t);u=V(P.get('bu') or (0,0,1));fw=V(P.get('bf') or (0,-1,0));b.ico(L+fw*.18,.07+.01*t,J)
        for s in(-1,1):
            e=L+u*(s*.8)+fw*(.12-.38);m=L+u*(s*.45)+fw*(.12-.38*.45**1.8)
            if t==1:b.tor(m,.06,.025,T_,dirz=u);b.tor(L+u*s*.15+fw*.11,.06,.025,T_,dirz=u)
            if t==2:[b.cone(m-u*s*.12*i,m-u*s*.12*i+fw*(.2-.03*i)+u*s*.2,.05,.004,T_,seg=8) for i in range(3)]
            if t==3:[b.cone(m+u*s*(.2-.2*i),m+u*s*(.28-.2*i)+fw*.26,.055,0,K_,seg=6) for i in range(3)];b.path([e,e+u*s*.15+fw*.1,e+u*s*.16+fw*.24],.05,.01,K_)
            if t==4:
                for i in range(4):b.cone(m-u*s*(.1*i-.1),m+u*s*(.34-.12*i)+fw*(.3-.04*i),.055,.004,M0(['#ffb52e','#fff0c0'][i%2],.6,.25),seg=8)
                b.cone(e,e+u*s*.22,.07,0,M0('#ff8a22',0,.3,4),seg=6)
    if w=='wraps':
        S,T_,J,K_,C=mt(t)
        for H,s in((R,-1),(L,1)):
            a=V(IK.arm(P,s)[2]-IK.arm(P,s)[1]).normalized();x,n=ax(a);b.cone(H-a*.26,H-a*.06,.13,.15,[None,M0('#6b4a2c',0,.7),S,K_,S][t]);b.tor(H-a*.07,.14,.025,T_,dirz=a);b.ico(H-a*.16+V((0,-.13,.03)),.05,J)
            for i in range(4):
                o=x*(i-1.5)*.06+a*.1
                if t==1:b.ball(H+o,.035,T_)
                if t==2:b.cone(H+o,H+o+a*.1,.035,.005,T_,seg=6)
                if t==3:b.path([H+o,H+o+a*.16+V((0,0,.04)),H+o+a*.3],.03,.004,K_)
                if t==4:b.cone(H+o,H+o+a*.24,.05,0,M0(['#ff8a22','#ffd35a'][i%2],0,.3,5),seg=6)
    if cls in('knight','paladin') and w!='greatsword':shieldx(b,L+V((.02,-.16,0)),t,cls=='knight')
    if cls=='warden':shieldx(b,L+V((.02,-.16,0)),t,False)
    if cls=='wizard' and w=='wand':bookx(b,L+V((.02,-.1,.22)),t)
    if cls=='sorcerer':
        o=L+V((0,-.06,.2));[b.ico(o+V((.17*math.cos(i*6.283/t),-.03,.17*math.sin(i*6.283/t))),.045,mt(t)[2]) for i in range(t)]
    if cls=='cleric' and w=='mace':b.ico(L+V((0,-.16,.13)),.06,mt(t)[2])
    if cls=='ranger':b.tor((-.28,.35,1.28),.14,.03,mt(t)[1],dirz=(-.18,.06,.6));b.ico((-.22,.48,1.05),.07,mt(t)[2])
    return b
def rig(P,yaw=50):
    b=B();p=bpy.data.objects.new('u',None);bpy.context.collection.objects.link(p);p.parent=b.root;p.location=(0,-P['lean']*.4,0);p.rotation_mode='ZXY';p.rotation_euler=(P['lean'],P['roll'],math.radians(P['tw']));b.up=p
    b.root.rotation_euler=(0,0,math.radians(yaw+P['yaw']));b.root.location=(P['x'],0,P['hop']);return b
def armor(cls,P,t):
    """armor pieces worn over the body: shoulders, collar, chest and belt, by armor type and rarity"""
    b=rig(P);k=ARM[cls];S,T_,J,K_,C=mt(t);robe=cls in('cleric','druid','wizard','sorcerer');fy=-.29;LT=M0(['','#4f5a30','#33507c','#2c1f42','#8a2a1c'][t],0,.75)
    def medal(z,r):
        c=V((0,fy-.02,z));b.tor(c,r,r*.22,T_,(math.pi/2-.1,0,0));b.ico(c+V((0,-.02,0)),r*.8,J)
        if t==4:[b.cone(c+V((r*math.cos(i*.785),0,r*math.sin(i*.785))),c+V((r*2*math.cos(i*.785),-.01,r*2*math.sin(i*.785))),r*.32,0,M0('#ffb52e',.6,.25),seg=6) for i in range(8)]
    if k=='plate':
        for s in(-1,1):
            p=V((s*.43,0,1.15));m=S if t!=3 else K_;b.ball(p,(.235+.01*t,.235,.185),m,(0,s*.25,0));b.tor(p+V((s*.02,0,-.07)),.225+.01*t,.03,T_,(0,s*.25,0));b.ball(p+V((s*.07,0,-.13)),(.17,.18,.11),m,(0,s*.3,0))
            if t==1:[b.ball(p+V((s*.1,-.19+.02*i,.02+.07*i)),.03,T_) for i in range(2)]
            if t==2:[b.cone(p+V((s*.05,-.08+.1*i,.1)),p+V((s*(.2+.02*i),-.02+.13*i,.4-.05*i)),.07,.005,T_,seg=8) for i in range(3)]
            if t==3:[b.cone(p+V((s*(.02+.08*i),-.04+.04*i,.14-.04*i)),p+V((s*(.14+.18*i),-.06,.44-.12*i)),.075,0,K_ if i%2 else S,seg=6) for i in range(3)];b.ico(p+V((s*.1,-.2,.02)),.06,J)
            if t==4:[b.cone(p+V((s*.04,-.06+.07*i,.1)),p+V((s*(.42-.06*i),.06+.1*i,.2+.13*i)),.07,.005,M0(['#ffb52e','#fff0c0'][i%2],.6,.25),seg=8) for i in range(4)];b.ico(p+V((s*.08,-.2,.03)),.07,J)
            b.box((s*.22,-.26,.5),(.2,.06,.26),m,rot=(-.12,0,s*.35),bev=.03);b.box((s*.22,-.3,.4),(.2,.04,.04),T_,rot=(-.12,0,s*.35),bev=.01)
        medal(1.0,.07+.012*t)
        if t>=3:b.tor((0,.02,1.23),.27,.07,S if t==4 else K_,(.15,0,0))
    if k=='leather':
        for s in((-1,) if t==1 else(-1,1)):
            p=V((s*.4,0,1.15));b.ball(p,(.22,.22,.16),LT,(0,s*.25,0));b.tor(p+V((s*.03,0,-.06)),.21,.025,T_,(0,s*.25,0))
            if t==1:[b.ball(p+V((s*.05*i,-.17,.02+.06*(1-i))),.03,T_) for i in range(3)]
            if t==3:[b.path([p+V((s*.04,-.08+.1*i,.1)),p+V((s*.2,-.1+.11*i,.28)),p+V((s*.18,-.12+.11*i,.46))],.055,.006,M0('#e8dcc8',0,.5)) for i in range(3)]
        b.limb((-.28,-.17,1.14),(.25,-.28,.74),.05,.05,LT)
        b.tor((0,0,.69),.34,.055,LT);b.box((0,-.35,.69),(.14,.05,.12),T_,bev=.02)
        for s in(-1,1):b.box((s*.24,-.27,.62),(.14,.1,.15),LT,rot=(0,0,s*.5),bev=.03);b.ball((s*.26,-.33,.63),.025,T_)
        if t in(2,4):
            for i in range(16):
                a=i*.3927;c=V((math.cos(a),.8*math.sin(a),0));f2=[M0('#dfe6f0',0,.95),M0('#9fb4d0',0,.95)] if t==2 else[M0('#ffb52e',.4,.35),M0('#fff0c0',.3,.4)]
                b.cone(c*.28+V((0,0,1.22)),c*(.52 if i%2 else .46)+V((0,0,1.03 if i%2 else 1.0)),.11,.01,f2[i%2],seg=5)
            b.tor((0,0,1.22),.24,.04,T_,sc=(1,.85,1))
        if t>1:medal(.98,.07+.012*t)
        if t==3:
            for i in range(9):a=-2.6+i*.26;b.box((.37*math.cos(a),.31*math.sin(a),.56),(.1,.04,.16),K_,rot=(0,0,a+1.57),bev=.02)
    if k=='robe':
        cp=lambda m:(b.cone((0,0,.94),(0,0,1.22),.47,.24,m,32),b.tor((0,0,.95),.47,.03,T_))
        if t==1:
            for s in(-1,1):b.box((s*.15,-.3,.82),(.11,.05,.62),C,rot=(-.2,0,0),bev=.015);b.box((s*.15,-.37,.54),(.12,.06,.05),T_,rot=(-.2,0,0),bev=.01)
            b.tor((0,0,1.2),.25,.05,C,sc=(1,.9,1));b.tor((0,0,.74),.35,.035,T_)
        if t>=2:cp(C);b.tor((0,0,.74),.35,.035,T_)
        if t==2:
            for i in range(10):a=i*.628;b.ico((.49*math.cos(a),.49*math.sin(a),.93),.035,J)
        if t==3:
            for i in range(7):a=.35+i*.4;b.cone((.27*math.cos(a),.24*math.sin(a),1.14),(.5*math.cos(a),.46*math.sin(a),1.62),.11,.005,C,seg=6)
            for i in range(3):a=-.6-i*1.0;b.ico((.62*math.cos(a),.62*math.sin(a),.75+.12*i),.075,J)
        if t==4:
            for i in range(14):a=i*.4488;b.cone((.46*math.cos(a),.46*math.sin(a),.95),(.6*math.cos(a),.6*math.sin(a),.84 if i%2 else .78),.07,0,M0('#ffb52e',.6,.25),seg=6)
            b.tor((0,0,.62),.64,.022,M0('#ffd35a',0,.3,5),(.18,.1,0))
            for i in range(4):a=i*1.571+.5;b.ico((.64*math.cos(a),.64*math.sin(a),.62+.07*math.sin(a)),.06,J)
        if t>1:medal(1.06,.075+.012*t)
    return b
if __name__=='__main__':
    O=os.environ.get('OG','/tmp/g');os.makedirs(O,exist_ok=True);exr(0,7);tx=f'/tmp/x_g{os.getpid()}.exr'
    TT=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(5);KK=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(20)
    for c in sys.argv[1].split(','):
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                if k not in KK:continue
                for t in TT:
                    for q in('w','m'):
                        if q=='m' and not t:continue
                        o=f'{O}/{q}_{c}_{j}_{t}_{k:02d}'
                        if os.path.exists(o+'_z.png'):continue
                        clear();astage();weap(c,w,P,t) if q=='w' else armor(c,P,t)
                        if not any(x.type=='MESH' for x in bpy.data.objects):
                            Image.new('RGBA',(256,256)).save(o+'.png');Image.new('LA',(256,256)).save(o+'_z.png');continue
                        shoot(o,tx,z0of(P))
    print('ALLDONE')
