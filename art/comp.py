"""Companions: eight young creatures, built round and big-headed, with the same twelve poses as the monsters."""
import sys;A_=sys.argv[:];sys.argv=['x'];exec(open('/home/claude/art/mon3.py').read().split("if __name__=='__main__':")[0])
def collar(b,p,r,c='#c93f2b',d=(0,-.5,1)):b.tor(p,r,.045,M(c,0,.6),dirz=V(d));b.ball(V(p)+V((0,-r*.95,-.07)),.06,GOLD())
def quad(b,pose,S,foot,body=(.3,.5,.3),z=.6,r=.1,q=Q4):piv(b,PV(pose,-.18));b.ball((0,.12,z),body,S);b.up=b.root;qlegs(b,S,pose,q,r,z-.08,foot)
def cwolf(b,pose):
    S=M('#8d94a6',0,.95);P=M('#e9ecf2',0,.95);K=M('#59607a',0,.95);hit=pose in('hit','rec');quad(b,pose,S,P,(.3,.5,.31),.62);b.ball((0,-.25,.66),(.27,.25,.3),P)
    h=V((0,-.5,1.12));b.ball(h,(.36,.34,.32),S);b.ball(h+V((0,-.12,-.1)),(.27,.26,.2),P);b.cone(h+V((0,-.22,-.08)),h+V((0,-.5,-.11)),.15,.08,P);b.ball(h+V((0,-.51,-.06)),.06,M('#16121a',0,.3));b.ball(h+V((0,-.34,-.2-(.1 if hit else 0))),(.1,.14,.04),M('#d0506a',0,.5))
    for x in(-1,1):b.cone(h+V((x*.2,.04,.2)),h+V((x*.28,.08,.58)),.14,.01,K,seg=10);b.cone(h+V((x*.2,-.01,.2)),h+V((x*.27,.02,.48)),.08,.01,M('#e8b0b0'),seg=10)
    eyes(b,h,.35,'#8fc4f4',.15,.075,.2,.06,-.85);[b.ball(h+V((x*.15,-.36,.065)),(.04,.03,.05),M('#14161f',0,.15)) for x in(-1,1)];[b.ball(h+V((x*.15-.015,-.39,.09)),.014,M('#ffffff',0,.2,2)) for x in(-1,1)];b.path([(0,.58,.75),(0,.85,1.05),(.06,.95,1.35)],.15,.05,S);b.ball((.06,.96,1.4),.09,P);collar(b,(0,-.36,.86),.27)
def cowl(b,pose):
    F=M('#8a6844',0,.95);P=M('#e2c79a',0,.95);D=M('#5d4329',0,.95);R_,L,Dd,S=biped(b,F,pose,fat=1.35,arm=.16,hand=.16);b.ball((0,-.15,.78),(.34,.32,.36),P);h=V((0,-.08,1.42));b.ball(h,(.46,.4,.4),F)
    for s in(-1,1):b.ball(h+V((s*.18,-.28,.04)),(.2,.13,.2),P);b.ball(h+V((s*.18,-.38,.04)),(.13,.06,.13),M('#ffb02e',0,.2,1.2));b.ball(h+V((s*.18,-.43,.04)),.075,M('#14100c',0,.1));b.ball(h+V((s*.18-.03,-.49,.08)),.025,M('#ffffff',0,.2,2));b.cone(h+V((s*.24,0,.24)),h+V((s*.46,.02,.6)),.13,0,D,seg=8)
    op=.1 if pose in('hit','wind') else 0;b.cone(h+V((0,-.36,-.08)),h+V((0,-.58,-.2)),.1,.01,M('#e0a040',0,.4),seg=8);b.cone(h+V((0,-.33,-.14)),h+V((0,-.46,-.2-op)),.06,.01,M('#c08030',0,.4),seg=8);collar(b,(0,-.03,1.1),.36,'#2f62b8',(0,0,1))
    for i in range(12):a=i*.9;b.cone((.38*math.cos(a),.28*math.sin(a),1.14-.04*(i%3)),(.5*math.cos(a),.38*math.sin(a),.94-.05*(i%3)),.1,.01,[F,P,D][i%3],seg=5)
def cdrake(b,pose):
    hit=pose in('hit','rec');S=M('#3fa88a',.05,.45);Y=M('#f4e2a4',0,.6);quad(b,pose,S,Y,(.32,.44,.34),.6,.11);b.ball((0,-.14,.56),(.24,.32,.28),Y);h=V((0,-.42,1.22)) if not hit else V((0,-.62,1.05));b.limb((0,-.12,.8),h,.2,.16,S);b.ball(h,(.34,.33,.3),S);b.ball(h+V((0,-.26,-.08)),(.22,.22,.16),S);b.ball(h+V((0,-.2,-.18-(.12 if hit else 0))),(.17,.2,.07),Y)
    for x in(-1,1):b.path([h+V((x*.16,.08,.2)),h+V((x*.26,.2,.38)),h+V((x*.24,.4,.44))],.07,.012,M(BONE));b.ball(h+V((x*.07,-.46,-.03)),.025,M('#1a3a30'));b.sheet([[h+V((x*.28,.05,.05)),h+V((x*.28,.08,-.12))],[h+V((x*.5,.16,.16)),h+V((x*.46,.16,-.08))]],M('#f0a04a',0,.6))
    eyes(b,h,.33,'#ffd23a',.16,.095,1.4,.08,-.8)
    if hit:[b.ball(h+V((0,-.55-.15*i,-.14-.04*i)),.07+.04*i,M(['#fff0a0','#ffc04a','#ff8a2a'][i],0,.4,6-i)) for i in range(3)]
    for i in range(5):b.cone((0,0+i*.14,.92-.04*i),(0,.07+i*.14,1.08-.05*i),.07,0,M('#f0a04a'),seg=6)
    b.path([(0,.5,.6),(.1,.85,.4),(.3,1.1,.42),(.5,1.15,.62)],.18,.05,S);b.cone((.5,1.15,.62),(.62,1.12,.82),.12,0,M('#f0a04a'),seg=4);wings(b,M('#f0a04a',0,.6),S,.6,.92,.2,FL(pose)*.7);collar(b,h+V((0,.12,-.26)),.21,'#7b4bb0')
def cgriff(b,pose):
    S=M('#d9a860',0,.9);W=M('#f6efe0',0,.95);B_=M('#8a5a34',0,.95);hit=pose in('hit','rec');quad(b,pose,S,M('#e8b84a',0,.5),(.29,.48,.3),.62);b.ball((0,-.26,.74),(.28,.26,.34),W);h=V((0,-.46,1.24));b.ball(h,(.33,.33,.32),W)
    b.cone(h+V((0,-.24,-.02)),h+V((0,-.5,-.1)),.13,.05,M('#f0a830',0,.35),seg=12);b.cone(h+V((0,-.46,-.08)),h+V((0,-.5,-.22)),.06,.005,M('#f0a830',0,.35),seg=8);b.cone(h+V((0,-.22,-.14)),h+V((0,-.4,-.16-(.1 if hit else 0))),.07,.02,M('#d08a20',0,.4),seg=8)
    eyes(b,h,.33,'#e8732a',.15,.08,.8,.07,-.82)
    for i in range(5):b.cone(h+V(((i-2)*.07,.08+.03*abs(i-2),.24)),h+V(((i-2)*.12,.28,.46-.04*abs(i-2))),.065,0,[W,B_][i%2],seg=6)
    for s in(-1,1):b.cone(h+V((s*.2,.06,.22)),h+V((s*.3,.1,.46)),.08,0,B_,seg=7)
    b.path([(0,.55,.68),(0,.85,.62),(.08,1.1,.8)],.06,.04,S);b.ball((.1,1.14,.86),(.11,.11,.13),B_);f=FL(pose)
    for s in(-1,1):
        a=V((s*.2,.05,.9))
        for i in range(6):t=i/5;e=a+V((s*(.95-.45*t),.2+.35*t,.75-.75*t+f*(1-t*.5)));b.limb(a+V((0,.06*i,0)),e,.085,.035,[W,S,B_][i%3 if i<5 else 2])
    collar(b,(0,-.36,.98),.26,'#2f7d4a')
def cuni(b,pose):
    S=M('#f7f4fb',0,.6);H_=M('#c7b6ee',0,.5);hit=pose in('hit','rec');quad(b,pose,S,M('#b9a4d8',0,.5),(.27,.46,.29),.72,.085,((-.2,-.34,-.3),(.2,-.34,-.2),(-.2,.46,.2),(.2,.46,.2)));h=V((0,-.5,1.4)) if not hit else V((0,-.62,1.18));b.limb((0,-.2,.86),h+V((0,.1,-.05)),.19,.15,S);b.ball(h,(.26,.3,.27),S);b.ball(h+V((0,-.28,-.09)),(.17,.2,.15),S)
    for s in(-1,1):b.cone(h+V((s*.15,.05,.2)),h+V((s*.21,.06,.42)),.07,.005,S,seg=10);b.ball(h+V((s*.06,-.46,-.07)),.02,M('#8a6aa8'))
    eyes(b,h,.27,'#5a3aa0',.14,.085,.5,.05,-.8);t=h+V((0,-.16,.2));b.cone(t,t+V((0,-.22,.52)),.065,.004,M('#ffe08a',.5,.2,3));[b.tor(t+V((0,-.22,.52))*(.15+.22*i),.06-.013*i,.012,GOLD(),dirz=(0,-.4,1)) for i in range(4)]
    for i in range(8):p=h+V((.02*math.sin(i*2),.12+.05*i,.24-.1*i));b.ball(p,(.09,.1,.12),[H_,M('#f2b6d8',0,.5),M('#9fd0f4',0,.5)][i%3])
    b.ball(h+V((.05,-.08,.24)),(.1,.12,.09),M('#f2b6d8',0,.5));b.path([(0,.54,.86),(0,.78,.8),(.05,.9,.5),(.02,.86,.28)],.1,.05,H_);b.path([(0,.54,.84),(.05,.82,.72),(.1,.96,.46)],.08,.03,M('#f2b6d8',0,.5));collar(b,(0,-.26,1.02),.2,'#1f7f86')
def csprout(b,pose):
    W=M('#8a6442',0,.95);G_=M('#6fbf52',0,.8);R_,L,D=arms3(pose)
    for i,x in enumerate((-.17,.17)):y=LY(pose,i,[-.06,.06][i]);u=LZ(pose,i);b.limb((x,0,.5),(x*1.1,y,.12+u),.14,.12,W);b.ball((x*1.1,y-.08,.08+u),(.15,.2,.09),W)
    piv(b,PV(pose,.2));b.ball((0,0,.85),(.38,.34,.46),W)
    for s,H in((V((-.3,0,.95)),R_),(V((.3,0,.95)),L)):b.limb(s,H,.085,.07,W);b.ball(H,.1,W);b.ball(H+V((.0,-.06,.1)),(.07,.03,.1),G_)
    eyes(b,V((0,0,.96)),.36,'#2a1c10',.14,.085,0,.04,-.92);b.ball((0,-.35,.8),(.07,.03,.035),M('#3a2012'))
    for s in(-1,1):b.ball((s*.23,-.28,.84),(.06,.03,.04),M('#e08a7a',0,.8))
    b.ball((0,.02,1.28),(.42,.38,.16),M('#5aa544',0,.9));b.limb((0,0,1.3),(.03,0,1.62),.035,.025,M('#5a9a3a'))
    for s,r in((-1,.28),(1,.32)):b.ball((.03+s*r*.75,0,1.7),(r*.8,.14,.1),G_,(0,-s*.45,0))
    for x,y,c in((-.24,-.2,'#f2b6d8'),(.2,-.26,'#ffe08a'),(.02,.2,'#f2b6d8')):b.ball((x,y,1.4),(.08,.08,.05),M(c,0,.6));b.ball((x,y,1.44),.03,M('#f0a830'))
def cwisp(b,pose):
    z={'walkA':.1,'walkB':-.04,'wind':.16}.get(pose,.02);b.root.location=(0,0,.35+z);hit=pose in('hit','rec');m=GOLD()
    b.cone((0,0,.42),(0,0,.5),.32,.34,m,seg=6,smooth=False);b.cone((0,0,1.1),(0,0,1.18),.34,.32,m,seg=6,smooth=False);b.cone((0,0,1.18),(0,0,1.42),.34,.06,m,seg=6,smooth=False);b.tor((0,0,1.5),.1,.025,m,rot=(1.57,0,0))
    for i in range(6):a=i*math.tau/6+.52;b.limb((.31*math.cos(a),.31*math.sin(a),.48),(.31*math.cos(a),.31*math.sin(a),1.12),.022,.022,m)
    b.ball((0,0,.78),(.23,.23,.25),M('#8fe6ff',0,.3,7 if not hit else 14));b.cone((0,0,.9),(.03,.03,1.12),.15,.01,M('#c8f6ff',0,.3,9))
    for s in(-1,1):b.ball((s*.085,-.22,.8),(.04,.03,.06),M('#123a52',0,.2))
    for i in range(3):a=i*2.1+(1 if pose=='walkA' else 0);b.ball((.55*math.cos(a),.55*math.sin(a),.6+.22*i),.045,M('#c8f6ff',0,.3,9))
    b.path([(0,.1,.4),(0,.25,.15),(.05,.45,-.02)],.1,.02,M('#8fe6ff',0,.3,4))
def cjelly(b,pose):
    """a small jellyfish who cannot stop dancing: pale glass bell, a warm heart, frilled rim, ribbon arms"""
    W=pose[:4]=='walk';ph=m.PH[0] if W else 0;sw=math.sin(2*math.pi*ph) if W else 0;bob=abs(math.cos(2*math.pi*ph))*.12 if W else 0
    z={'wind':.16,'hit':.02,'rec':.06}.get(pose,.05)+bob;sq={'wind':.82,'hit':1.18,'rec':1.06}.get(pose,1)*(1-.06*abs(sw));c=V((sw*.18,0,1.02+z));tilt=sw*.28
    G=M('#b9a2ec',0,.15,.08,.78);F=M('#9a7fe0',0,.25,.1);H=M('#ff8fc8',0,.3,1.1 if pose!='hit' else 4)
    b.shell(c,.5,G,lambda v:v.z>-.12,rot=(0,tilt,0),sc=(1/sq**.5,1/sq**.5,sq*1.05))
    b.ball(c+V((0,.02,.06)),(.22,.22,.2),H);b.ball(c+V((0,.02,.08)),(.11,.11,.1),M('#ffe0f0',0,.3,2.5))
    for i in range(14):a=i*math.tau/14;r=.5/sq**.5;b.ball(c+V((r*math.cos(a),r*math.sin(a),-.07+math.sin(a)*tilt*-.5*r)),(.075,.075,.05),F)
    eyes(b,c+V((0,0,.1)),.53,'#241c3a',.16,.09,0,.0,-.99)
    b.path([c+V((-.08,-.525,-.07)),c+V((0,-.545,-.12)),c+V((.08,-.525,-.07))],.018,.018,M('#241c3a',0,.4))
    for s_ in(-1,1):b.ball(c+V((s_*.27,-.46,-.05)),(.065,.03,.04),M('#ff7ab8',0,.6,.3))
    t=c+V((.3,.1,.34));R_=M('#c93f2b',0,.5)
    for s_ in(-1,1):b.ball(t+V((s_*.09,0,.02)),(.1,.05,.065),R_,(0,s_*.4,0))
    b.ball(t,.045,M('#a8301f',0,.5))
    b.ball(c+V((0,.02,-.12)),(.16,.16,.14),M('#ff9fd0',0,.3,.15));b.limb(c+V((0,.02,.0)),c+V((0,.02,-.2)),.13,.11,M('#ff9fd0',0,.3,.15))
    def rope(P,r1,r2,mt):
        n=len(P)-1;b.path(P,r1,r2,mt)
        for i in range(1,n):b.ball(P[i],r1+(r2-r1)*i/n,mt)
    hit=pose=='hit';spread=1.5 if hit else 1.0
    for i in range(4):
        a=i*math.tau/4+.4;r=.1;k=.16*math.sin(i*1.7+ph*6.28*2) if W else .05*math.sin(i*2.1)
        P=[c+V((r*.5*math.cos(a),r*.5*math.sin(a),.02)),c+V((r*math.cos(a),r*math.sin(a),-.12))]
        for j in range(1,10):q=j/9;P.append(c+V((r*math.cos(a)*(1+q*.9*spread)+math.sin(q*3+i)*.1+k*q-sw*q*.35,r*math.sin(a)*(1+q*.7*spread)+math.cos(q*3+i)*.08,-.12-q*.78*(1.1 if pose=='wind' else 1))))
        rope(P,.075,.024,M(['#ff9fd0','#b49aff'][i%2],0,.3,.15))
    for i in range(8):
        a=i*math.tau/8;r=.4/sq**.5;k=.2*math.sin(i*2.3+ph*6.28) if W else .06*math.sin(i*1.3)
        P=[c+V((r*.8*math.cos(a),r*.8*math.sin(a),.0)),c+V((r*math.cos(a),r*math.sin(a),-.09))]
        for j in range(1,8):q=j/7;P.append(c+V((r*math.cos(a)*(1+.25*q*spread)+k*q-sw*q*.5,r*math.sin(a)*(1+.2*q*spread),-.1-q*.62)))
        rope(P,.034,.012,M('#d8ccff',0,.3,.2))
    if hit:
        for i in range(10):a=i*.63;b.ball(c+V((.85*math.cos(a),.6*math.sin(a),-.5+.15*math.sin(i*1.9))),.05,M('#fff3a0',0,.3,9))
    if pose=='wind':b.tor(c+V((0,0,-.1)),.62,.02,M('#ffe08a',0,.3,6),rot=(0,0,0))
def cmimic(b,pose):
    b.root.scale=(.82,)*3;mimic(b,pose)
    for i,(x,y) in enumerate(((-.36,-.24),(.36,-.24),(-.36,.24),(.36,.24))):u=.12 if pose=='walkA' and i in(0,3) or pose=='walkB' and i in(1,2) else 0;b.ball((x,y,.02+u),(.13,.17,.09),M('#5a3018',0,.7))
    b.ball((.42,-.4,.62),(.1,.06,.07),M('#c93f2b',0,.6));b.ball((.62,-.4,.62),(.1,.06,.07),M('#c93f2b',0,.6));b.ball((.52,-.43,.62),.05,M('#a8301f'))
def cstorm(b,pose):
    """a small, grumpy-cute thundercloud: puffs of grey-white cloud, a sleepy face, a lightning-bolt tail"""
    W=pose[:4]=='walk';ph=m.PH[0] if W else 0;sw=math.sin(2*math.pi*ph) if W else 0;bob=abs(math.cos(2*math.pi*ph))*.1 if W else 0
    z={'wind':.12,'hit':.04,'rec':.06}.get(pose,.06)+bob;c=V((sw*.12,0,1.05+z));dark=pose=='wind'
    CL=M('#6c7594' if dark else '#aab4cc',0,.7);CS=M('#59617e' if dark else '#7f89a8',0,.7)
    for (x,y,zz,r) in [(0,0,0,.42),(-.36,.05,-.06,.3),(.36,.05,-.06,.3),(-.2,.05,.24,.28),(.2,.08,.22,.3),(0,.12,.3,.26),(-.52,.1,-.16,.2),(.52,.1,-.16,.2),(0,.2,-.18,.36)]:
        b.ball(c+V((x,y,zz)),(r,r*.9,r*.85),CL if zz>-.1 else CS)
    eyes(b,c+V((0,0,.02)),.4,'#2a2f45',.14,.08,0,.0,-.99)
    b.path([c+V((-.07,-.41,-.1)),c+V((0,-.425,-.14)),c+V((.07,-.41,-.1))],.016,.016,M('#2a2f45',0,.4))
    for s_ in(-1,1):b.ball(c+V((s_*.24,-.34,-.08)),(.06,.03,.035),M('#ff9ab0',0,.6,.3))
    Y=M('#ffd84a',0,.3,3 if pose!='hit' else 8)
    k=.06*sw
    P=[c+V((.05,.3,-.42)),c+V((.24+k,.3,-.6)),c+V((.02+k,.3,-.62)),c+V((.2+k,.3,-.9))]
    for i in range(3):b.path([P[i],P[i+1]],.05-.012*i,.04-.012*i,Y)
    if W:
        for i in range(3):q=(ph+i/3)%1;b.ball(c+V((-.25+i*.25,-.05,-.45-q*.5)),(.025,.025,.045),M('#8fd0ff',0,.2,1.5))
    if pose=='hit':
        for i in range(6):a=i*1.05;x0=.6*math.cos(a);z0=.45*math.sin(a)
        for i in range(6):
            a=i*1.05;p0=c+V((.55*math.cos(a),-.1,.4*math.sin(a)));p1=p0+V((.22*math.cos(a+.6),-.05,.22*math.sin(a+.6)));p2=p1+V((.2*math.cos(a-.5),0,.2*math.sin(a-.5)))
            b.path([p0,p1,p2],.025,.015,M('#fff3a0',0,.3,9))
    if dark:b.tor(c+V((0,0,-.05)),.7,.02,M('#ffe08a',0,.3,6),rot=(0,0,0))
COMP=dict(cstorm=cstorm,cjelly=cjelly,cwolf=cwolf,cowl=cowl,cdrake=cdrake,cgriff=cgriff,cuni=cuni,csprout=csprout,cwisp=cwisp,cmimic=cmimic)
ALLM.update(COMP)
if __name__=='__main__':
    O='/tmp/cm';os.makedirs(O,exist_ok=True);reset();setup(240,240,24);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1;sc.view_settings.exposure=.35
    K=[0,2,6] if len(A_)>1 and A_[1]=='q' else range(12)
    for n in COMP:
        for k in K:
            o=f'{O}/{n}_{k:02d}.png'
            if os.path.exists(o):continue
            clear();mstage(n);pose(n,k);render(o)
    from PIL import Image
    if len(K)==3:
        W=Image.new('RGB',(960,1440),'#443e50')
        for i,n in enumerate(COMP):
            for j,k in enumerate(K):
                if j<2 or 1:m=Image.open(f'{O}/{n}_{k:02d}.png').resize((160,160));W.paste(m,(i%2*480+j*160,i//2*160),m)
        W.crop((0,0,960,640)).save('/tmp/t/comp.png')
    else:
        for n in COMP:
            W=Image.new('RGBA',(960,720))
            for k in range(12):m=Image.open(f'{O}/{n}_{k:02d}.png');W.paste(m,(k%4*240,k//4*240))
            W.save(f'/home/claude/game/img/f_{n}.webp',quality=84,method=5)
    print('COMPOK')
