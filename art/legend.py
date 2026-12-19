"""One model per legendary item, each built around its name."""
import sys,os;sys.path.insert(0,'/home/claude/art');import ik as IK;sys.path.insert(0,'/home/claude/art')
import gear as GR
from gear import *
P_=lambda st,tr,gm,wd,cl,dk:dict(st=st,tr=tr,gm=gm,wd=wd,cl=cl,dk=dk)
LG=dict(sword=P_('#fff0c0','#f2b430','#ff9a2a','#7a2a1c','#f6e3b0','#a8641f'),hammer=P_('#eef2f8','#d8b04a','#4fb4ff','#6a5a4a','#f4f6fa','#8a96b0'),mace=P_('#2a2226','#8a2430','#ff2a3a','#241a1c','#3a141c','#1c1416'),axe=P_('#2c2226','#5a3a34','#ff6a1a','#3a2420','#3a2622','#1e1618'),
 spear=P_('#b8f070','#6a8f3a','#b6ff5a','#6b4a2a','#4a6a2a','#4a331e'),staff=P_('#c8d8f0','#8fa8d0','#59e0ff','#3a4460','#2c3a5c','#2a3350'),wand=P_('#ff6ac0','#8a3ad0','#ff5ad8','#5a1f5a','#5a1f6a','#341040'),bow=P_('#dfe8ff','#b8c8ff','#eaf2ff','#26306a','#1c2450','#1a2048'),
 lute=P_('#2a1a22','#d8b04a','#ff3a5a','#2a1218','#4a1020','#1c0e14'),gizmo=P_('#e0a040','#f0c870','#6af0ff','#8a5228','#7a4a26','#8a5a20'),wraps=P_('#8f8a80','#6a6a60','#9dff6a','#6a6458','#6a6458','#55524a'),greatsword=P_('#8a8f9c','#5a5f6e','#6ac8ff','#4a3a30','#5a6070','#4a4e5a'),dagger=P_('#2a2230','#6a1a2a','#ff1f3f','#1c141c','#2a1a24','#1a141c'))
E_=lambda c,s=5,a=1:M0(c,0,.3,s,a)
def star(b,c,r,m,n=5,f=(0,-1,0),a0=1.571):
    q=V(f).to_track_quat('Z','Y')
    for i in range(n):a=a0+i*6.283/n;b.cone(c,V(c)+q@V((math.cos(a),math.sin(a),0))*r,r*.36,0,m,seg=4)
def dawnbreaker(b,h,d,L=1.0):
    """a half sun rises from the hilt and the blade is its first ray"""
    x,n=ax(d);g=h+d*.13;Gd=M0('#f2b430',.9,.2);b.cone(h-d*.2,g,.045,.05,M0('#7a2a1c'));b.ico(h-d*.25,.085,E_('#ff9a2a',4))
    b.cone(g-d*.02,g+d*.05,.26,.26,Gd,32);b.ball(g+d*.04,(.2,.2,.2),E_('#ffb52e',4))
    for i in range(9):a=math.pi*(i/8);u=x*math.cos(a)+d*math.sin(a);b.cone(g+u*.17,g+u*(.46 if i%2==0 else .34),.055,0,[Gd,E_('#ff8a22',5)][i%2],seg=6)
    for w,t,m in((.2,.03,M0('#f0a828',.85,.22)),(.085,.07,E_('#ffd65a',3))):b.box(g+d*(.22+L*.45),(w,t,L*.9),m,dirz=d,bev=.012)
    b.cone(g+d*(.22+L*.9),g+d*(.5+L*.9),.13,0,E_('#ffd65a',3),seg=4,smooth=False)
def verdict(b,h,d,L=1.35):
    """a slab of mountain with the sentence carved into it"""
    x,n=ax(d);S=M0('#8a8f9c',0,.9);D_=M0('#6a6f7e',0,.95);I=M0('#3a3e4a',.8,.4);R_=E_('#6ac8ff',7);b.cone(h-d*.5,h+d*.14,.055,.055,M0('#4a3a30'));b.ico(h-d*.55,.12,S)
    b.box(h+d*.18,(.56,.2,.16),I,dirz=d,bev=.04);b.box(h+d*(.26+L*.48),(.4,.16,L*.92),S,dirz=d,bev=.05)
    for i,(o,w) in enumerate(((.16,.1),(-.17,.1),(.18,.08))):b.box(h+d*(.45+.36*i)+x*o,(w,.19,.2),D_,dirz=d,bev=.03)
    b.cone(h+d*(.24+L*.94),h+d*(.5+L*.94),.25,.06,S,seg=4,smooth=False);b.box(h+d*(.5),(.45,.19,.08),I,dirz=d,bev=.02)
    for i in range(4):
        c=h+d*(.66+.21*i)
        for s in(-1,1):b.box(c+n*.09*s,(.05,.02,.15),R_,dirz=d,bev=0);b.box(c+n*.09*s+d*.03*(i%2)+x*.05*(1 if i%2 else -1),(.13,.02,.035),R_,dirz=d,bev=0)
def widow(b,h,d,L=.5):
    """eight legs for a guard, a red hourglass on the blade"""
    x,n=ax(d);K_=M0('#1a141c',.7,.2);b.cone(h-d*.14,h+d*.1,.04,.04,K_);b.ball(h+d*.13,(.1,.1,.1),K_);b.ball(h-d*.18,.075,K_)
    for s in(-1,1):
        for i in range(4):a=-.5+i*.45;u=x*s*math.cos(a)+d*math.sin(a);p=h+d*.13;b.path([p,p+u*.2+n*.05,p+u*.3-d*.02+d*.12*(i-1)],.026,.006,K_)
    b.path([h+d*.16,h+d*(.16+L*.4)+x*.05,h+d*(.16+L*.75)+x*.03,h+d*(.2+L)-x*.07],.08,.012,M0('#4a3a52',.85,.18))
    for q in(-1,1):b.cone(h+d*(.3+.09*q)+n*.0,h+d*.3,.085,.01,E_('#ff1f3f',7),seg=4,smooth=False)
    b.ico(h+d*(.2+L)-x*.07,.045,E_('#ff1f3f',7))
def splitter(b,h,d):
    """a cracked black moon of an axe, still molten where it was broken"""
    d=V(d).normalized();fw=V((0,-1,0)) if abs(d.y)<.8 else V((0,0,-1));fw=(fw-d*fw.dot(d)).normalized();sd=d.cross(fw);O=M0('#2c2226',.5,.35);b.cone(h-d*.5,h+d*1.0,.055,.055,M0('#3a2420'));b.cone(h+d*1.0,h+d*1.25,.09,0,O,seg=6)
    def wedge(s,R_,r0,r1,m,th,a0,a1):
        rows=[]
        for k in range(13):a=a0+(a1-a0)*k/12;u=fw*s*math.cos(a)+d*math.sin(a);rows.append([h+d*.78+u*r0,h+d*.78+u*(r0+r1)/2,h+d*.78+u*r1*R_])
        b.sheet(rows,m,th)
    wedge(1,1,.04,.56,O,.14,-1.25,1.25);wedge(1,1,.5,.62,E_('#ff6a1a',7),.07,-1.3,1.3);wedge(-1,1,.04,.34,O,.12,-.8,.8);wedge(-1,1,.3,.38,E_('#ff6a1a',7),.06,-.85,.85)
    for i in range(5):
        a=-.9+i*.45;u=fw*math.cos(a)+d*math.sin(a);v=fw*math.cos(a+.16)+d*math.sin(a+.16)
        for s in(-1,1):b.path([h+d*.78+u*.12+sd*s*.08,h+d*.78+v*.3+sd*s*.085,h+d*.78+u*.5+sd*s*.08],.022,.018,E_('#ff8a2a',8))
def oathkeeper(b,h,d):
    """a white temple on a haft, winged, with the oath's seal burning on each face"""
    d=V(d).normalized();x,n=ax(d);W=M0('#f0f3f8',.1,.35);Gd=M0('#e3b04a',.9,.25);b.cone(h-d*.35,h+d*.7,.05,.05,M0('#5a6a9a'));b.ico(h-d*.4,.08,E_('#4fb4ff',5));c=h+d*.82;b.box(c,(.34,.66,.36),W,dirz=d,bev=.05)
    for y in(-.24,.24):b.box(c+n*y,(.4,.09,.42),Gd,dirz=d,bev=.03)
    b.cone(c+d*.18,c+d*.42,.22,.02,Gd,seg=4,smooth=False)
    for s in(-1,1):
        b.tor(c+n*s*.34,.12,.028,E_('#4fb4ff',7),dirz=n);b.ico(c+n*s*.35,.075,E_('#bfe6ff',8));b.tor(c+x*s*.18,.11,.025,E_('#4fb4ff',7),dirz=x)
        for i in range(4):b.cone(c+x*s*.15-d*.05+d*.04*i,c+x*s*(.58-.07*i)+d*(.1+.15*i),.07,.008,W,seg=8)
def mercy(b,h,d):
    """a burning heart caged in thorns"""
    d=V(d).normalized();K_=M0('#2a2226',.8,.3);b.cone(h-d*.25,h+d*.45,.045,.045,K_);c=h+d*.7;b.ico(c,.17,E_('#ff2a3a',9));b.ball(h-d*.27,.07,K_)
    for i in range(6):
        u,v=[q for q in ax(d)];a=i*1.047;w=u*math.cos(a)+v*math.sin(a);b.path([h+d*.42,c+w*.24-d*.1,c+w*.25+d*.1,c+d*.32],.035,.03,K_)
        for k,z in((.24,-.12),(.26,.06)):b.cone(c+w*k+d*z,c+w*(k+.2)+d*(z+.05),.05,0,K_,seg=6)
    b.cone(c+d*.28,c+d*.52,.06,0,K_,seg=6)
def starfall(b,h,up,fw,pull):
    """a strip of night sky, bent and strung with starlight"""
    h=V(h);up=V(up);fw=V(fw);N_=M0('#26306a',.3,.25);sd=up.cross(fw).normalized();pts=[h+up*(t*.95)+fw*(.16-.5*abs(t)**1.9) for t in(-1,-.8,-.55,-.25,0,.25,.55,.8,1)];b.path(pts[4:],.075,.03,N_);b.path(pts[4::-1],.075,.03,N_);F=tuple(sd if sd.y<0 else -sd)
    for i,p in enumerate(pts):
        if i!=4:star(b,p+fw*.03,[.23,.12,.17,.12,0,.12,.17,.12,.23][i],M0('#ffd860' if i%2==0 else '#8fb4ff',.3,.3),5 if i%2==0 else 4,F)
    star(b,h+fw*.2,.2,M0('#ffd860',.3,.3),5,F);P=V(pull) if pull else None
    for e in(pts[0],pts[-1]):b.cone(e,P or(pts[0]+pts[-1])/2,.014,.014,E_('#dff0ff',9))
    if P:
        dr=(h+fw*.1-P).normalized();b.cone(P,P+dr*1.0,.03,.02,E_('#9fc0ff',8));star(b,P+dr*1.08,.2,E_('#fff6c8',9),5,F)
def stormeye(b,c,d,r,lit,k=0):
    """an eye that never shuts, in a ring of thundercloud"""
    c=V(c);d=V(d).normalized();f=V((-.35,-1,.15)).normalized();q=f.to_track_quat('Z','Y')
    b.ball(c,r,M0('#f4f8ff',0,.2,1));b.ball(c+f*r*.55,(r*.62,)*3,E_('#39c8ff',6));b.ball(c+f*r*.98,(r*.22,r*.2,r*.42),M0('#081020',0,.2))
    for i in range(9):
        a=i*.698+k*.5;u=q@V((math.cos(a),math.sin(a),0));b.ball(c+u*r*1.5,r*(.42+.14*(i%3)),M0(['#5a6a8c','#7688ac','#46557a'][i%3],0,.95))
        if i%3==0:b.path([c+u*r*1.6,c+u*r*2.15+d*r*.25,c+u*r*2.2-d*r*.2,c+u*r*2.8],r*.11,r*.03,E_('#c8f6ff',9))
def stormstaff(b,h,d,lit,k):
    h=V(h);d=V(d).normalized();b.cone(h-d*.8,h+d*.82,.045,.055,M0('#3a4460',.5,.4))
    for i in range(6):b.tor(h-d*(.6-.24*i),.06,.02,M0('#8fa8d0',.8,.3),dirz=d)
    stormeye(b,h+d*1.06,d,.17,lit,k)
def encore(b,c,d):
    """the instrument they were buried with, strings still burning"""
    c=V(c);d=V(d).normalized();K_=M0('#24161e',.2,.2);Gd=M0('#d8b04a',.9,.25);z=V((0,-1,0)).cross(d).normalized();b.ball(c,(.3,.14,.36),K_,(0,-.9,0));b.tor(c+V((0,-.06,0)),.29,.025,Gd,(math.pi/2,0,0));b.ball(c+V((0,-.12,0)),.11,E_('#ff3a5a',7))
    for s in(-1,1):b.path([c+d*.15+z*s*.22,c+d*.5+z*s*.4,c+d*.86+z*s*.26,c+d*1.0+z*s*.38],.055,.015,K_);b.ico(c+d*1.0+z*s*.38,.05,E_('#ff3a5a',6))
    b.cone(c+d*.2,c+d*.95,.05,.04,K_);b.ball(c+d*1.0,(.12,.1,.12),M0(BONE_))
    for s in(-1,1):b.ball(c+d*1.02+z*s*.045+V((0,-.09,0)),.032,E_('#ff3a5a',8))
    for i in(-1,0,1):b.cone(c-d*.12+z*i*.05+V((0,-.15,0)),c+d*.9+z*i*.03+V((0,-.06,0)),.011,.011,E_('#ffd35a',9))
    for i in range(5):p=c+d*(.1+.17*i)+V((0,-.12,0));b.cone(p,p+V((.02,0,.2+.06*(i%2))),.05,0,E_(['#ff8a22','#ff3a5a'][i%2],6),seg=6)
BONE_='#e9dfc4'
def mountain(b,H,a,s):
    """fists of living rock"""
    S=M0('#8f8a80',0,.95);D_=M0('#6f6a62',0,.95);Gn=E_('#9dff6a',7);x,n=ax(a);b.cone(H-a*.34,H-a*.1,.15,.2,D_,7,False);b.box(H+a*.03,(.34,.32,.3),S,dirz=a,bev=.07)
    for i in range(3):b.box(H+x*(i-1)*.115+a*.2,(.1,.26,.12),D_ if i%2 else S,dirz=a,bev=.03)
    for k in(-1,1):b.box(H+n*k*.165+a*.02,(.2,.02,.035),Gn,dirz=a,bev=0);b.box(H+n*k*.165+x*.05-a*.04,(.03,.02,.14),Gn,dirz=a,bev=0)
    for i in range(4):u=x*math.cos(i*1.57)+n*math.sin(i*1.57);b.cone(H-a*.24+u*.14,H-a*.34+u*.28,.07,0,S,seg=5,smooth=False)
    b.ball(H-a*.12+V((0,0,.16)),(.13,.1,.05),M0('#6da043',0,1))
def chaos(b,h,d,k):
    """it is holding you as much as you are holding it"""
    d=V(d).normalized();x,n=ax(d);F=M0('#b03a9a',0,.35);pts=[h-d*.16+x*.03]
    for i in range(1,8):pts.append(h+d*(-.16+.12*i)+(x*math.sin(i*1.3+k)+n*math.cos(i*1.3+k))*(.03+.013*i))
    b.path(pts,.07,.045,F);e=pts[-1]
    for i in(2,4,6):b.ball(pts[i]+V((0,-.06,.01)),.04,E_('#ffe14a',5));b.ball(pts[i]+V((0,-.095,.01)),.018,M0('#14060c'))
    for s in(-1,1):b.path([e,e+d*.12+x*s*.05,e+d*.22+x*s*.15,e+d*.3+x*s*.1],.04,.008,E_(['#ff5ad8','#5af0ff'][s>0],6))
    for i in range(5):a=i*1.257+k*.7;b.ico(e+d*.1+x*math.cos(a)*.24+n*math.sin(a)*.24,.04,E_(['#ff5ad8','#5af0ff','#ffe14a','#8dff5a','#ff8a22'][i],7))
def machine(b,c,k,lit):
    """every gear turns, nothing sticks, nobody knows who made it"""
    B_=M0('#e0a040',.9,.22);S=M0('#c8d4e4',.9,.2);C=E_('#6af0ff',8);b.box(c+V((0,.05,0)),(.26,.46,.26),M0('#7a3a1c',.2,.35),bev=.05);b.box(c+V((0,.05,.0)),(.29,.12,.29),B_,bev=.03)
    for i in range(3):a=i*2.094+k*.5;o=V((.1*math.cos(a),0,.05+.1*math.sin(a)));b.cone(c+o+V((0,-.16,0)),c+o+V((0,-.62,0)),.06,.07,S);b.ball(c+o+V((0,-.62,0)),.05,C)
    b.tor(c+V((0,-.3,.05)),.19,.03,B_,(math.pi/2,0,0));b.tor(c+V((0,-.5,.05)),.19,.03,B_,(math.pi/2,0,0))
    for s,r,z in((-1,.17,.06),(1,.17,.06),(0,.15,.24)):
        ct=c+(V((s*.17,.08,z)) if s else V((0,.1,z)));nn=V((1,0,0)) if s else V((0,0,1));q=nn.to_track_quat('Z','Y');b.tor(ct,r*.72,.03,B_,dirz=nn);b.ball(ct,.05,C)
        for i in range(8):a=i*.785+k*.35*(s or 1);b.box(ct+q@V((math.cos(a),math.sin(a),0))*r*.95,(.055,.055,.055),B_,dirz=nn,bev=.01)
    b.ball(c+V((0,.3,.12)),(.13,.1,.13),E_('#6af0ff',4,.8));b.tor(c+V((0,.3,.12)),.14,.022,B_,(math.pi/2,0,0))
def root(b,h,d):
    """cut from the tree that holds up the sky, and still growing"""
    h=V(h);d=V(d).normalized();x,n=ax(d);W=[M0('#6b4a2a',0,.9),M0('#83603a',0,.9)]
    for j in range(2):b.path([h+d*(-.8+.215*i)+(x*math.sin(i*1.5+j*3.14)+n*math.cos(i*1.5+j*3.14))*.045 for i in range(9)],.05,.04,W[j])
    t=h+d*.92
    for s in(-1,1):b.path([t-d*.06,t+x*s*.17+d*.08,t+x*s*.15+d*.3,t+x*s*.27+d*.42],.045,.01,W[0])
    b.ball(t+d*.36,(.11,.035,.34),E_('#b6ff5a',5),tuple(d.to_track_quat('Z','Y').to_euler()));b.box(t+d*.34,(.025,.09,.5),M0('#f4ffe0',0,.3,6),dirz=d,bev=0)
    for i in range(7):p=h+d*(-.6+.23*i);s=-1 if i%2 else 1;b.ball(p+x*s*.13,(.11,.035,.06),M0(['#6fc23a','#9be05a'][i%2],0,.5),(0,s*.5,0))
    for i,s in((3,1),(6,-1)):
        p=h+d*(-.6+.23*i)-x*s*.1
        for k in range(5):b.ball(p+V((math.cos(k*1.257)*.055,-.04,math.sin(k*1.257)*.055)),.035,M0('#ff9ad0',0,.5,1))
        b.ball(p+V((0,-.07,0)),.03,E_('#ffe14a',4))
def lshield(b,c,w,cls):
    """each legendary one-hander brings a shield to match"""
    c=V(c);T=LG[w];S,T_,J=M0(T['st'],.6,.3),M0(T['tr'],.85,.25),E_(T['gm'],6);f=V((0,-.08,0))
    if w=='sword':
        b.ball(c+f,(.2,.06,.2),E_('#ffb52e',5))
        for i in range(20):a=i*.3927;u=V((math.cos(a),0,math.sin(a)));b.cone(c+u*.24+f*.6,c+u*(.66 if i%2==0 else .5),.07,0,[T_,E_('#ff8a22',4)][i%2],seg=6)
    if w=='hammer':
        for s in(-1,1):
            for i in range(4):b.cone(c+V((s*.28,0,.02)),c+V((s*(.72-.09*i),.02,.05+.17*i)),.08,.01,S,seg=8)
        b.tor(c+f,.19,.03,J,(math.pi/2,0,0));b.box(c+f*1.2,(.05,.04,.3),J,bev=0);b.box(c+f*1.2+V((0,0,.05)),(.2,.04,.05),J,bev=0)
    if w=='spear':
        for i in range(10):a=i*.628;u=V((math.cos(a),0,math.sin(a)));b.ball(c+u*.45,(.15,.05,.08),M0(['#6fc23a','#9be05a'][i%2],0,.5),(0,-a,0))
        for i in range(5):a=i*1.257;b.path([c+f*.8,c+V((.17*math.cos(a),-.1,.17*math.sin(a))),c+V((.36*math.cos(a+.4),-.06,.36*math.sin(a+.4)))],.04,.015,M0('#83603a',0,.9))
        b.ico(c+f*1.5,.1,J)
    if w=='axe':
        b.ball(c+f*.2,(.43,.09,.47),M0('#2c2226',.5,.35))
        for i in range(7):a=i*.9;b.path([c+f*1.1,c+V((.18*math.cos(a+.2),-.1,.18*math.sin(a+.2))),c+V((.4*math.cos(a),-.06,.42*math.sin(a)))],.025,.018,E_('#ff6a1a',8))
        for i in range(8):a=i*.785+.39;b.cone(c+V((.38*math.cos(a),0,.4*math.sin(a))),c+V((.6*math.cos(a),0,.62*math.sin(a))),.08,0,M0('#1e1618',.5,.4),seg=5,smooth=False)
def lweap(cls,w,P,k):
    b=rig(P);R=V(P['r']);L=V(P['l']);D=V(P['d']).normalized();LD=V(P.get('ld') or D).normalized();hid=P.get('hide');lit=P['lit']
    # off-hand pieces come from the stock rig in this item's colors, the weapon itself is replaced
    keep=TR[4];TR[4]=LG[w];skin_(4);TR[4]=keep;old={n:G[n] for n in('sword','slab','axe','hammer','mace','staff','spear','wand','cannon','bow','lute')};no=lambda*a,**q:None
    for n in old:
        if not(n=='lute' and w=='bow'):G[n]=no
    try:G['arms'](b,cls,w,P,R,L,D)
    finally:G.update(old);skin_(0)
    if w=='sword' and not hid:dawnbreaker(b,R,D,.95 if cls!='rogue' else 1.05)
    if w=='greatsword':verdict(b,R,D)
    if w=='dagger':widow(b,R,D);widow(b,L,LD)
    if w=='axe':splitter(b,R,D)
    if w=='hammer' and not hid:oathkeeper(b,R,D)
    if w=='mace':mercy(b,R,D)
    if w=='bow':starfall(b,L,P.get('bu') or(0,0,1),P.get('bf') or(0,-1,0),R if P.get('pull') else None)
    if w=='staff':
        if cls=='monk':stormeye(b,R+D*.95,D,.11,lit,k);stormeye(b,R-D*.95,-D,.11,lit,k)
        else:stormstaff(b,R,D,lit,k)
    if w=='lute':encore(b,P.get('lu') or(-.12,-.38,.85),P.get('lud') or(1,-.05,.45))
    if w=='wraps':
        for H,s in((R,-1),(L,1)):mountain(b,H,V(IK.arm(P,s)[2]-IK.arm(P,s)[1]).normalized(),s)
    if w=='wand':chaos(b,R,D,k)
    if w=='gizmo':machine(b,L+V((0,-.14,.06)),k,lit)
    if w=='spear' and not hid:root(b,R,D)
    if cls in('knight','paladin','warden') and w!='greatsword':lshield(b,L+V((.02,-.16,0)),w,cls)
    return b
def larmor(cls,P,k):
    b=rig(P);q=ARM[cls]
    if q=='plate':
        """Aegis of Kings: a crown on each shoulder, ermine and crimson between them"""
        I=M0('#f4ecd8',.5,.25);Gd=M0('#f0b430',.9,.2);Rb=E_('#ff2a4a',4);Cr=M0('#a3182a',0,.6);W=M0('#f8f4ec',0,.95)
        for s in(-1,1):
            p=V((s*.46,0,1.15));b.ball(p,(.25,.25,.19),I,(0,s*.25,0));b.tor(p+V((s*.02,0,.09)),.2,.045,Gd,(0,s*.2,0))
            for i in range(7):a=i*.8976;u=V((math.cos(a)*.2,math.sin(a)*.2,0));b.cone(p+u+V((s*.02,0,.1)),p+u*1.25+V((s*.03,0,.36)),.06,.004,Gd,seg=6);b.ball(p+u*1.25+V((s*.03,0,.37)),.03,Rb)
            b.box((s*.23,-.25,.5),(.22,.07,.3),I,rot=(-.12,0,s*.35),bev=.03);b.box((s*.23,-.3,.37),(.23,.05,.05),Gd,rot=(-.12,0,s*.35),bev=.01)
        for i in range(14):a=i*.4488;b.ball((.31*math.cos(a),.27*math.sin(a),1.2),(.1,.1,.085),W);b.ball((.37*math.cos(a+.2),.33*math.sin(a+.2),1.2),.02,M0('#14100c'))
        b.box((0,-.31,.72),(.2,.04,.66),Cr,rot=(-.08,0,0),bev=.02);b.box((0,-.36,.42),(.22,.04,.05),Gd,bev=.01)
        c=V((0,-.35,.98));b.ball(c,(.12,.05,.13),Gd);b.ico(c+V((0,-.05,0)),.07,Rb)
        for i in range(3):b.cone(c+V((.06*(i-1),0,.1)),c+V((.09*(i-1),-.01,.22)),.035,0,Gd,seg=6)
    if q=='leather':
        """Nightstalker Hide: the beast is still looking out from the shoulder"""
        K_=M0('#16161f',0,.8);K2=M0('#2a2a3a',0,.9);Ey=E_('#7df0ff',9);Bn=M0('#e8e4da',0,.5);p=V((-.43,-.02,1.2))
        b.ball(p,(.24,.28,.2),K_);b.ball(p+V((0,-.26,-.02)),(.15,.16,.11),K_);b.ball(p+V((0,-.4,.0)),(.05,.04,.04),M0('#000000',0,.2))
        for s in(-1,1):b.cone(p+V((s*.12,.03,.12)),p+V((s*.18,.08,.4)),.085,0,K_,seg=8);b.ball(p+V((s*.09,-.25,.07)),(.045,.035,.03),Ey,(0,s*.4,0));b.cone(p+V((s*.07,-.34,-.07)),p+V((s*.07,-.37,-.22)),.025,0,Bn,seg=6)
        for i in range(18):a=i*.349;z=(i%3)*.06;b.cone((.27*math.cos(a),.22*math.sin(a),1.22-z),(.52*math.cos(a),.44*math.sin(a),.96-z),.1,.0,[K_,K2][i%2],seg=4)
        for i in range(3):b.path([(.34+.09*i,-.12+.1*i,1.2),(.46+.08*i,-.16+.1*i,1.36),(.44+.08*i,-.2+.1*i,1.56)],.05,.005,Bn)
        for i in range(5):a=-2.5+i*.47;b.cone((.3*math.cos(a),.27*math.sin(a),1.08),(.34*math.cos(a),.35*math.sin(a),.9),.035,0,Bn,seg=6)
        b.tor((0,0,.69),.34,.06,K2)
        for i in range(8):a=i*.785;b.cone((.35*math.cos(a),.3*math.sin(a),.68),(.48*math.cos(a),.42*math.sin(a),.3+.08*(i%2)),.11,.0,[K2,K_][i%2],seg=4)
        b.ball((0,-.36,.69),(.1,.04,.1),Bn);[b.ball((s*.04,-.4,.7),.022,Ey) for s in(-1,1)]
    if q=='robe':
        """Robe of Nine Moons: nine of them, each at its own phase, always circling"""
        N_=M0('#1c2560',0,.6);Sv=M0('#d8e2f8',.8,.25);b.cone((0,0,.93),(0,0,1.22),.5,.25,N_,32);b.tor((0,0,.94),.5,.03,Sv);b.tor((0,0,.74),.35,.035,Sv)
        rows=[[(math.cos(a)*(.28+.16*t),math.sin(a)*(.25+.16*t)+.04,1.16+t*(.5*max(0,math.sin(a))**.6+.04)) for t in(0,.5,1)] for a in[(-.15+i*.16) for i in range(22)]];b.sheet(rows,N_,.04)
        for i in range(11):a=i*.571+.2;star(b,V((.5*math.cos(a),.5*math.sin(a),1.0)),.07,E_('#f4f8ff',6),4,(math.cos(a),math.sin(a),.4))
        c=V((0,-.4,1.02));b.tor(c,.1,.03,Sv,(math.pi/2,0,0));b.ball(c+V((.03,-.03,.02)),.085,M0('#f0d070',0,.4))
        for i in range(9):
            a=i*.698+k*.22;r=.8;p=V((r*math.cos(a),r*math.sin(a),.78+.16*math.sin(a+1)));s=.062+.022*(i%3);b.ball(p,s,M0(['#f0d070','#7fb0e8','#e09050','#a880e0','#d8e0ee'][i%5],0,.45))
            if i%2:b.ball(p+V((s*.5,-s*.3,s*.2)),s*.9,M0('#1c2560',0,.9))
        b.tor((0,0,.8),.8,.009,E_('#9fb8ff',4),(.16,-.1,0))
    return b
if __name__=='__main__':
    O=sys.argv[2] if len(sys.argv)>2 else '/tmp/l';os.makedirs(O,exist_ok=True);exr(0,7);tx=f'/tmp/x_l{os.getpid()}.exr';KK=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(20)
    for c in sys.argv[1].split(','):
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                if k not in KK:continue
                for q in('w','m'):
                    o=f'{O}/{q}_{c}_{j}_4_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();lweap(c,w,P,k) if q=='w' else larmor(c,P,k)
                    if not any(x.type=='MESH' for x in bpy.data.objects):Image.new('RGBA',(256,256)).save(o+'.png');Image.new('LA',(256,256)).save(o+'_z.png');continue
                    shoot(o,tx,z0of(P))
    print('ALLDONE')
