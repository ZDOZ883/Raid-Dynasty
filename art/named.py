"""Belger, Coyeen and Vinarius: the same bodies as everyone, with faces of their own."""
import sys,os;sys.path.insert(0,'/home/claude/art');AV=sys.argv[1:];sys.argv=['x']
import bare
from bare import *
G=bare.G;SK,HR,SC=G['SK'],G['HR'],G['SC'];WHO={'bel':('paladin','human'),'coy':('rogue','elf'),'vin':('druid','human'),'mec':('ranger','human')}
SK.update(bel='#c98f68',coy='#e3bfa4',vin='#c79a78',mec='#d9a179');HR.update(bel='#37302e',coy='#17161f',vin='#efeae0',mec='#a8471f');SC.update(bel=1.04,coy=1.03,vin=1.0,mec=1.02)
NC=dict(bel='#234a94',coy='#1f4a4c',vin='#8a3f22',mec='#5b3a63');NT=dict(vin='#e0b04a',mec='#e08a2c');CUR=[None];hx0=bare.headx
def headx(b,cls,sp,P,h,hair,C,tr,skin):
    n=CUR[0];old=HR[sp];HR[sp]=HR.get(n,old);hx0(b,cls,sp,P,h,hair,C,tr,skin);HR[sp]=old;hh=M0(HR[n],0,.71);hh.pass_index=3;be=M0(HR[n],0,.74)
    if n=='bel':
        b.shell(h,.43,hh,lambda v:v.z>-.3 and(v.y>-.2 or v.z>.5));b.ball(h+V((0,-.2,-.27)),(.28,.2,.17),be);b.ball(h+V((0,-.33,-.2)),(.17,.09,.1),be)
        for x in(-1,1):b.ball(h+V((x*.28,-.12,-.16)),(.1,.17,.19),be);b.box(h+V((x*.15,-.375,.15)),(.16,.05,.045),be,rot=(0,x*.12,0),bev=.015)
        for i in range(7):a=i*.9;b.ball(h+V((.22*math.cos(a),.02+.2*math.sin(a),.36)),(.15,.15,.1),hh)
        b.limb(h+V((.2,-.36,.2)),h+V((.17,-.385,-.1)),.016,.012,M('#e8b89a',0,.5));b.box((0,-.29,.93),(.2,.05,.34),M('#f2ead8'),rot=(-.1,0,0));b.ico((0,-.33,1.0),(.09,.04,.09),M('#ffd86a',.3,.3,1.5))
    if n=='coy':
        b.shell(h,.425,hh,lambda v:v.z>-.12 and(v.y>-.2 or v.z>.5))
        for x,y,z,r in((-.24,-.1,.33,.0),(-.12,-.16,.38,.0),(.12,-.16,.38,.0),(.24,-.08,.33,.0),(-.16,.1,.4,.0),(.02,.06,.43,.0),(.18,.12,.39,.0),(-.2,.26,.26,.0),(.0,.3,.29,.0),(.2,.27,.25,.0)):b.cone(h+V((x,y,z)),h+V((x*1.15,y+.3,z+.1-max(0,y)*.5)),.14,.02,hh,seg=10)
        b.cone(h+V((.03,-.26,.36)),h+V((.1,.12,.56)),.1,.025,M0('#3fd0c0',0,.6),seg=10)
        for x in(-1,1):b.box(h+V((x*.145,-.375,.13)),(.14,.05,.045),be,rot=(0,x*.2,x*.25),bev=.015);b.cone(h+V((x*.375,-.13,.1)),h+V((x*.35,-.17,-.13)),.07,.02,hh,seg=10)
        b.cone(h+V((0,-.33,-.27)),h+V((0,-.39,-.45)),.085,.02,be,seg=12);b.ball(h+V((0,-.385,-.16)),(.09,.03,.022),be)
        b.tor(h+V((.46,.0,-.14)),.05,.018,GOLD(),(0,1.57,0))
    if n=='vin':
        b.shell(h,.43,hh,lambda v:v.z>-.55 and(v.y>-.16 or v.z>.55));b.ball(h+V((0,.26,-.3)),(.34,.17,.44),hh)
        for x,l in((-.12,.42),(0,.6),(.12,.42)):b.cone(h+V((x,-.27,-.2)),h+V((x*.5,-.36,-.2-l)),.15,.02,be,seg=12)
        for x in(-1,1):b.path([h+V((x*.04,-.4,-.13)),h+V((x*.2,-.4,-.17)),h+V((x*.3,-.33,-.3))],.06,.015,be);b.ball(h+V((x*.29,-.1,-.16)),(.1,.18,.2),be);b.box(h+V((x*.15,-.37,.15)),(.18,.06,.055),be,rot=(0,-x*.15,0),bev=.02)
        for i in range(13):a=i*math.tau/13;l=M0(['#6da043','#c9622a','#e0a83a'][i%3],0,.7);l.pass_index=3;b.cone(h+V((.39*math.cos(a),.37*math.sin(a),.2)),h+V((.56*math.cos(a+.25),.53*math.sin(a+.25),.36)),.085,.01,l,seg=6)
    if n=='mec':
        br=M('#d8a03a',.95,.25);dk=M('#3a2a22',0,.6);gl=M('#59e0d0',.1,.15,1.6)
        b.shell(h,.425,hh,lambda v:v.z>-.2 and(v.y>-.2 or v.z>.5))
        for x,y,z,r in((-.2,-.16,.5,.4),(.02,-.22,.56,.0),(.22,-.12,.5,-.45),(-.08,.1,.6,.2),(.14,.14,.57,-.3),(-.28,.12,.42,.7),(.3,.16,.4,-.7)):b.cone(h+V((x*.8,y*.8,z*.72)),h+V((x*1.35,y*1.1-.04,z*1.16)),.13,.015,hh,seg=10)
        st=M('#2f8f86',0,.75);fr=M('#4a5566',.35,.4);gl2=M('#ff9a1f',.0,.12,.12)
        for dz in(-.035,0,.035):b.tor(h+V((0,.0,.2+dz)),.43-abs(dz)*.25,.036,st,(.2,0,0))
        for x in(-1,1):
            c=h+V((x*.165,-.4,.285));R_=(-.22,0,x*.3)
            b.box(c,(.335,.13,.27),fr,rot=R_,bev=.085);b.box(c+V((x*.012,-.05,.012)),(.265,.08,.2),gl2,rot=R_,bev=.065)
            b.box(c+V((x*.012-.05,-.092,.05)),(.075,.014,.035),M('#fff1cf',0,.2,.5),rot=(-.22,.5,x*.3),bev=.01)
            b.box(h+V((x*.36,-.22,.25)),(.06,.13,.12),fr,rot=(-.2,0,x*.9),bev=.025)
            b.box(h+V((x*.15,-.385,.09)),(.15,.05,.04),be,rot=(0,x*.18,0),bev=.015)
        b.box(h+V((0,-.44,.28)),(.09,.05,.06),fr,rot=(-.22,0,0),bev=.02);b.ball(h+V((0,-.36,-.3)),(.085,.07,.09),be)
        b.tor((0,-.33,.95),.085,.03,br,(1.57,0,0));b.ball((0,-.35,.95),(.04,.03,.04),gl)
        for i in range(8):a=i*math.tau/8;b.box((.12*math.cos(a),-.33,.95+.12*math.sin(a)),(.04,.04,.04),br,rot=(0,-a,0))
s=bare.s
def rp(a,c):
    global s;assert s.count(a)>=1,a;s=s.replace(a,c)
rp("s=SC[sp];","s=SC[sp];CUR[0]=NK=sp;sp=RB[sp];");rp("    plate=cls in('knight','paladin','warden');","    cloth=NC[NK];tr=NT.get(NK,tr);plate=cls in('knight','paladin','warden');");rp("GOLD() if cls=='paladin' else M('#9c8a4a'","M('#c9d2e0',.9,.3) if cls=='paladin' else M('#9c8a4a'")
G.update(headx=headx,CUR=CUR,NC=NC,NT=NT,RB={k:v[1] for k,v in WHO.items()});exec(s,G);act=G['act']
import inspect
if __name__=='__main__':
    O=AV[1] if len(AV)>1 else '/tmp/d';K=[int(x) for x in AV[2].split(',')] if len(AV)>2 else range(20);os.makedirs(O,exist_ok=True);exr(0,16);t=f'/tmp/x_n{os.getpid()}.exr';body_=body
    for n in AV[0].split(','):
        c=WHO[n][0]
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                o=f'{O}/{c}_{n}_{j}_{k:02d}'
                if k not in K or os.path.exists(o+'_z.png'):continue
                clear();astage();body_(c,n,P,w);shoot(o,t,z0of(P))
    print('ALLDONE')
