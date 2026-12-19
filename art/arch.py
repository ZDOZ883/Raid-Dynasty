"""Archers: a real draw. Bow arm out, string hand to the cheek with an arrow on it, release, reach for the next."""
import sys;sys.argv,AV=[sys.argv[0]],sys.argv[1:]
exec(open('mon3.py').read().split("if __name__=='__main__'")[0])
md=m.__dict__;AR=[None];_a3,_pv=md['arms3'],md['PV']
def A3(pose,a=1):
    k=AR[0]
    if not k:return _a3(pose,a)
    F=V((0,-1,0));w=0
    if pose[:4]=='walk':w=.1*math.sin(2*math.pi*m.PH[0]);pose='idle'
    if k=='bow':return {'idle':(V((-.3,-.5+w,.82)),V((.5,-.5-w,.9)),F),'wind':(V((.16,-.1,1.13)),V((.34,-.86,1.1)),F),'hit':(V((-.2,.42,1.2)),V((.34,-.92,1.08)),F),'rec':(V((-.34,.34,1.32)),V((.46,-.66,.95)),F)}[pose]
    return {'idle':(V((.1,-.34+w*.4,.82)),V((.3,-.72+w*.4,.8)),F),'wind':(V((.14,-.3,1.1)),V((.3,-.74,1.06)),F),'hit':(V((.14,-.16,1.16)),V((.3,-.58,1.2)),F),'rec':(V((.0,-.62,.86)),V((.32,-.66,.74)),F)}[pose]
md['arms3']=A3;g['arms3']=A3
md['PV']=lambda p,v:(_pv(p,v) if not AR[0] else {'wind':-.05,'hit':-.09}.get(p,.03));g['PV']=md['PV']
_LY=md['LY'];md['LY']=lambda p,i,v:(_LY(p,i,v) if not AR[0] or p[:4]=='walk' else (.26,-.3)[i] if p in('wind','hit') else (.1,-.12)[i])
def quiver(b,c='#6b3f24'):
    a,z=V((-.16,.3,.7)),V((-.3,.36,1.3));b.cone(a,z,.1,.13,M(c,0,.8));b.tor(z,.13,.025,GOLD(),(.2,-.2,0))
    for i in range(4):q=z+V((.05*math.cos(i*1.6),.05*math.sin(i*1.6),0));b.cone(q,q+V((-.05,.03,.2)),.016,.016,M('#e8d3a0'));b.cone(q+V((-.04,.02,.14)),q+V((-.07,.04,.3)),.05,.03,M('#c8372d'),seg=5)
def drawbow(b,pose,R,L):
    q=None
    if pose=='wind':q=R+V((.1,-.06,.02))
    tilt={'wind':(.1,0,1),'hit':(.1,-.06,1)}.get(pose,(.15,-.35,1));u=V(tilt).normalized();f=V((0,-1,0));f=(f-u*f.dot(u)).normalized()
    bow(b,L+V((0,-.06,0)),u,f,q)
    if pose in('idle','walkA','walkB'):b.cone(R+V((0,.3,-.1)),R+V((.06,-.5,.1)),.018,.018,M('#e8d3a0'));b.cone(R+V((.06,-.5,.1)),R+V((.07,-.64,.13)),.05,0,STEEL(),seg=8)
    if pose=='rec':b.cone(R+V((0,0,.25)),R+V((.05,0,-.45)),.018,.018,M('#e8d3a0'))
def arched(k):
    def w(fn):
        def f(b,p):
            AR[0]=k
            try:fn(b,p)
            finally:AR[0]=None
        return f
    return w
@arched('bow')
def barcher(b,pose):
    R,L,D=md['bonebody'](b,pose);h=V((0,-.04,1.5));md['skull'](b,h,.36,'#6fe3ff');b.shell(h+V((0,.03,0)),.42,M('#4a5a6b',0,.8),lambda v:v.z>-.7 and(v.y>-.2 or v.z>.6));quiver(b,'#4a3a30');drawbow(b,pose,R,L)
@arched('bow')
def garcher(b,pose):
    R,L,D,S=md['biped'](b,'#8fbf45',pose);H=M('#5c3f86',0,.85);h=V((0,-.05,1.45));b.ball(h,(.4,.37,.33),S)
    for x in(-1,1):b.cone(h+V((x*.33,.02,.02)),h+V((x*.82,.1,.22)),.13,.01,S,seg=12);b.cone(h+V((x*.12,-.33,-.17)),h+V((x*.12,-.38,-.05)),.03,.005,M(BONE),seg=8)
    eyes(b,h,.4,'#ffd23a',.15,.085,1.2)
    for x in(-.15,.15):b.ball(h+V((x,-.41,.03)),.03,M('#111111'))
    b.cone(h+V((0,-.34,-.02)),h+V((0,-.55,-.08)),.07,.02,S);b.shell(h+V((0,.02,.04)),.43,H,lambda v:v.z>.35 or v.y>.35);b.cone(h+V((0,.2,.3)),h+V((0,.72,.42)),.2,.0,H,seg=14)
    b.cone((0,0,.4),(0,0,.74),.37,.29,H);b.tor((0,0,.72),.29,.04,M('#3d2416'));quiver(b);drawbow(b,pose,R,L)
@arched('bow')
def asp(b,pose):
    S=M('#23212e',0,.5);T=M('#1f5fa8',.2,.5);R,L,D,_=md['biped'](b,S,pose);b.cone((0,0,.36),(0,0,.72),.36,.29,M('#f2ead8',0,.8));b.box((0,-.33,.5),(.14,.05,.36),GOLD());b.tor((0,0,.72),.3,.05,GOLD());b.tor((0,0,1.12),.27,.075,GOLD(),sc=(1,.85,1));h=V((0,-.05,1.48));b.ball(h,(.28,.3,.29),S);b.cone(h+V((0,-.16,-.04)),h+V((0,-.58,-.1)),.16,.07,S);b.ball(h+V((0,-.59,-.08)),.05,M('#000000'))
    for s in(-1,1):b.cone(h+V((s*.15,.04,.2)),h+V((s*.2,.06,.66)),.1,.01,S,seg=10);b.cone(h+V((s*.15,0,.24)),h+V((s*.19,.02,.56)),.055,0,GOLD(),seg=8)
    b.tor(h+V((0,.02,.13)),.28,.05,T,(.15,0,0));eyes(b,h,.28,'#ffd23a',.12,.05,6,.06,-.86);quiver(b,'#1f5fa8');drawbow(b,pose,R,L)
@arched('bow')
def harcher(b,pose):
    K=M('#2a2c3c',.8,.35);G_='#b06bff';R,L,D,S=md['biped'](b,K,pose,arm=.11,hand=.12);C=M('#3a2560',0,.85);h=V((0,-.04,1.48));b.shell(h,.4,C,lambda v:v.y>-.45 or v.z>.62);b.cone(h+V((0,.15,.28)),h+V((0,.6,.2)),.22,.02,C,seg=14);b.ball(h,.31,M('#05040a',0,1));b.box(h+V((0,-.33,.03)),(.36,.06,.06),M(G_,0,.3,8),bev=.01);b.cone((0,.02,.34),(0,.02,.8),.4,.28,C)
    for x in(-1,1):b.ball((x*.36,0,1.12),(.17,.18,.14),K)
    quiver(b,'#3a2560');drawbow(b,pose,R,L)
    if pose=='wind':b.ball(L+V((0,-.3,.02)),.09,M(G_,0,.3,9))
@arched('xb')
def slinger(b,pose):
    b.root.scale=(.96,)*3;R,L,D,S=md['biped'](b,'#b0693a',pose);b.ball((0,-.1,.82),(.24,.2,.3),M('#e8d59a',0,.7));h=V((0,-.02,1.45));b.ball(h,(.3,.32,.28),S);b.cone(h+V((0,-.15,-.05)),h+V((0,-.5,-.1)),.2,.12,S);b.ball(h+V((0,-.5,-.1)),(.13,.1,.1),S);eyes(b,h,.3,'#ffe14a',.16,.07,2,.12,-.7)
    b.shell(h+V((0,0,.02)),.34,STEEL(),lambda v:v.z>.3);b.tor(h+V((0,0,.13)),.33,.045,STEEL())
    for x in(-1,1):b.cone(h+V((x*.2,.1,.2)),h+V((x*.36,.28,.5)),.06,0,M(BONE),seg=8)
    b.path([(0,.2,.55),(0,.6,.25),(.1,1,.2)],.14,.04,S);b.box((0,0,.62),(.6,.44,.1),M('#5a3320'),bev=.03)
    f=(L-R).normalized() if pose in('wind','hit') else V((0,-.97,-.16)).normalized() if pose!='rec' else V((0,-.75,-.66)).normalized()
    if pose=='wind':f=V((0,-1,0))
    if pose=='hit':f=V((0,-.97,.24)).normalized()
    c=(R+L)/2+V((0,0,.08));t=c+f*.62;W=M('#8a4f24');b.cone(c-f*.45,t,.075,.06,W,seg=8);b.cone(c-f*.62,c-f*.4,.11,.08,W,seg=8)
    cock=pose in('idle','walkA','walkB','wind');P=[t+V((x*.5,0,0))-f*(.3*abs(x)**1.6) for x in(-1,-.7,-.35,0,.35,.7,1)];b.path(P,.045,.045,STEEL());n=c+V((0,0,.06)) if cock else t-f*.28
    for e in(P[0],P[-1]):b.cone(e,n,.012,.012,M('#fff3d8',0,.5,.4))
    if cock:b.cone(n,n+f*.72,.025,.025,M('#e8d3a0'));b.cone(n+f*.72,n+f*.9,.06,0,STEEL(),seg=8)
L_=dict(barcher=barcher,garcher=garcher,asp=asp,harcher=harcher,slinger=slinger);ALLM.update(L_)
def apose(n,k):
    b=B();yaw=-58
    if k<4:p=('idle','wind','hit','rec')[k]
    else:ph=(k-4)/8;m.PH[0]=ph;p='walkA' if math.cos(2*math.pi*ph)>=0 else 'walkB'
    ALLM[n](b,p);b.root.rotation_euler=(0,0,math.radians(yaw));l=b.root.location;s=b.root.scale;dx,dz,sx,sz={'wind':(.04,0,1.02,.98),'hit':(.07,0,1,1.01)}.get(p,(0,0,1,1))
    if k>=4:dz=-.02+.045*abs(math.sin(2*math.pi*m.PH[0]))
    b.root.location=(l.x+dx,l.y,l.z+dz);b.root.scale=(s.x*sx,s.y*sx,s.z*sz)
import os,bpy
N=AV[0].split(',');fr=[int(x) for x in AV[1].split(',')] if len(AV)>1 else range(12);O='/tmp/m3' if len(AV)<2 else '/tmp/m4';os.makedirs(O,exist_ok=True)
reset();setup(240,240,22 if len(AV)<2 else 10);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1;sc.render.resolution_x=sc.render.resolution_y=240
for n in N:
    for k in fr:clear();mstage(n);apose(n,k);render(f'{O}/{n}_{k:02d}.png')
print('ALLDONE')
