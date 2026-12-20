"""What is left after the second funeral: the same clothes, on the same bones.
   python3 skel.py pv | body <names> | tav <names>   (a class name, or bel/coy/vin/mec/wyn)"""
import sys,os;AQ=sys.argv[1:];sys.argv=['x'];sys.path.insert(0,'/home/claude/art')
import named;from named import *
import bare as BR,body as BDY
from kit import bpy,M,V
BONE_='#e9dfc6';NM5=['bel','coy','vin','mec','wyn','phi'];GL_=dict(bel='#ffd86a',coy='#59f0a8',vin='#8dff5a',mec='#b07bff',wyn='#ff4a3a',phi='#ffb13a')
def bm():return M(BONE_,0,.62)
def dk():return M('#17121c',0,.9)
EYE=['#6ad8ff']
def bone(b,a,c,r=.045):
    a=V(a);c=V(c);d=(c-a).normalized();m=bm();b.limb(a,c,r,r,m)
    for p,s in((a,1),(c,-1)):b.ball(p+d*s*.01,(r*1.55,)*3,m)
def SKULL(b,h,skin):
    m=bm();D=dk();G_=M(EYE[0],0,.2,7)
    b.ball(h+V((0,.02,.03)),(.405,.4,.385),m);b.ball(h+V((0,-.2,-.12)),(.3,.2,.2),m)
    for x in(-1,1):
        b.ball(h+V((x*.155,-.315,.005)),(.115,.075,.115),D);b.ball(h+V((x*.15,-.375,.005)),(.036,.022,.04),G_)
        b.box(h+V((x*.16,-.345,.135)),(.2,.08,.05),m,rot=(.15,x*.16,-x*.28),bev=.022);b.ball(h+V((x*.27,-.25,-.12)),(.085,.09,.055),m)
        b.cone(h+V((x*.03,-.395,-.065)),h+V((x*.012,-.385,-.135)),.03,.022,D,seg=10)
    b.box(h+V((0,-.31,-.2)),(.27,.14,.1),m,bev=.04)
    J=h+V((0,-.02,-.035));b.box(J+V((0,-.27,-.27)),(.27,.15,.09),m,rot=(.08,0,0),bev=.04)
    for x in(-1,1):b.limb(J+V((x*.14,-.22,-.27)),h+V((x*.28,.0,-.17)),.045,.05,m)
    b.box(h+V((0,-.35,-.262)),(.22,.06,.03),D,bev=.005)
    for i in range(6):b.box(h+V((-.0875+.035*i,-.383,-.243)),(.028,.022,.038),M('#f6f0dc',0,.4),bev=.007);b.box(h+V((-.0875+.035*i,-.378,-.288)),(.028,.022,.032),M('#f6f0dc',0,.4),bev=.007)
    b.path([h+V((.1,-.31,.28)),h+V((.15,-.27,.33)),h+V((.13,-.2,.365)),h+V((.2,-.12,.36))],.009,.004,D)
def ARM(b,S,e,H,sl,caster,plate,hw):
    if caster:b.limb(S,e,.12,.1,sl);b.limb(e,e.lerp(H,.5),.1,.135,sl);bone(b,e.lerp(H,.3),H,.038);return
    b.limb(S,S.lerp(e,.5),.125,.115,sl);d=(e-S).normalized()
    for i in range(5):a=i*1.257;u=V((math.cos(a),math.sin(a),0));u=(u-d*u.dot(d))*.09;p=S.lerp(e,.48);b.cone(p+u,p+u*1.05+d*(.07+.03*(i%2)),.045,.004,sl,seg=6)
    bone(b,S.lerp(e,.3),e,.045)
    if plate:b.limb(e.lerp(H,.1),e.lerp(H,.75),.085,.095,sl);bone(b,e,H,.04)
    else:
        n=(H-e).normalized().cross(V((0,0,1)));n=n.normalized()*.028 if n.length>.1 else V((.028,0,0));bone(b,e+n,H+n,.028);bone(b,e-n,H-n,.026)
def HAND(b,H,fw):
    m=bm();b.ball(H,(.088,)*3,m);s=fw.cross(V((0,0,1)));s=s.normalized() if s.length>.1 else V((1,0,0))
    for i in range(4):b.ball(H+fw*.06+s*(-.06+.04*i)+V((0,-.03,0)),(.03,)*3,m)
def RIBS(b,cls):
    m=bm();D=dk();b.ball((0,-.1,.95),(.235,.2,.235),D);b.box((0,-.315,.97),(.04,.03,.27),m,bev=.012)
    for i in range(4):
        z=1.08-.078*i;w=.15+.035*math.sin(i*1.1+.4)
        for x in(-1,1):b.path([V((0,-.315,z)),V((x*w*.6,-.305,z+.012)),V((x*w,-.25,z-.012)),V((x*w*1.12,-.18,z-.035))],.022,.016,m)
def LEGB(b,kn,an):m=bm();n=V((.026,0,0));b.limb(kn,kn.lerp(an,.12),.12,.105,m) if 0 else None;b.ball(kn+V((0,-.03,0)),(.088,)*3,m);bone(b,kn+n,an+n,.034);bone(b,kn-n,an-n,.026)
def patch(s):
    def rp(a,c,n=1):
        nonlocal s;assert s.count(a)>=1,a[:70];s=s.replace(a,c)
    i=s.index("b.limb(S,e,.125,.105,sl);b.limb(e,H-(H-e)");j=s.index("\n",i);s=s[:i]+"ARM(b,S,e,H,sl,caster,plate,hw)"+s[j:]
    rp("b.ball(H,(.112,)*3,hm)","HAND(b,H,fw);hm=bm()")
    rp("b.limb(kn,an,.125,.105,lm)","LEGB(b,kn,an)")
    i=s.index("b.ball(h,(r,r*.95,r*.96),skin)");j=s.index("    if sp=='gnome':",i);s=s[:i]+"SKULL(b,h,skin)\n    ear=.36;mz=-.17\n"+s[j:]
    rp("elif sp in('elf',):","elif sp in('elf','sk','human'):pass\n    elif 0:")
    rp("    sl=skin if cls=='barbarian'","    if not plate and not robe and cls not in('warlock',):RIBS(b,cls)\n    sl=skin if cls=='barbarian'")
    rp("    if sp=='dwarf':\n","    if 0:\n");return s
class Px:
    """lets everything through but what is painted in certain colors: a skull keeps its hair, not its stubble"""
    def __init__(s,b,bad):object.__setattr__(s,'_b',b);object.__setattr__(s,'_x',bad)
    def __getattr__(s,n):
        f=getattr(s._b,n)
        if not callable(f) or n not in('ball','cone','box','path','shell','sheet','limb','tor','ico'):return f
        return lambda *a,**k:None if any(x is m for x in [*a,*k.values()] for m in s._x) else f(*a,**k)
    def __setattr__(s,n,v):setattr(s._b,n,v)
X_=dict(ARM=ARM,HAND=HAND,SKULL=SKULL,RIBS=RIBS,LEGB=LEGB,bm=bm,dk=dk)
for d_ in(BR.G,named.G):
    for n in['sk','human','elf']+NM5:d_['SK'][n]=BONE_
SK['giant']=BONE_;HR['sk']='#4a4038';SC['sk']=1.0
hp0=BR.headx;hn0=named.headx
def hplain(b,cls,sp,P,h,hair,C,tr,skin):
    hp0(b if cls=='barbarian' else Px(b,[M0(HR['giant'],0,.71)]),cls,'giant',P,h,hair,C,tr,skin)
def hnamed(b,cls,sp,P,h,hair,C,tr,skin):
    n=named.CUR[0];bad=[M0(HR[n],0,.74),M0('#8a5f45',0,.85)] if n in('bel','wyn','mec') else []
    hn0(Px(b,bad),cls,sp,P,h,hair,C,tr,skin)
GP=dict(BR.G);GP.update(X_);GP['headx']=hplain;exec(patch(BR.s),GP)
GN=dict(named.G);GN.update(X_);GN['headx']=hnamed;exec(patch(named.s),GN)
CLS_='knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split()
def who(n):return(WHO[n][0],GN,n) if n in NM5 else(n,GP,'sk')
def skbody(n,P,w,arms=False):
    c,g,s=who(n);EYE[0]=GL_.get(n,'#6ad8ff')
    if arms:g['act'](c,s,P,w);return
    old=g['arms'];g['arms']=lambda*a,**k:None
    try:g['act'](c,s,P,w)
    finally:g['arms']=old
if __name__=='__main__':
    import hero4
    from hero4 import nframes
    fr=lambda n,c,w:nframes(n,c,w) if n in NM5 else frames(c,w)
    if AQ[0]=='pv':
        from PIL import Image
        reset();setup(360,360,14);L=AQ[1].split(',') if len(AQ)>1 else CLS_+NM5;W=Image.new('RGB',(7*300,((len(L)+6)//7)*300),'#6c6a80')
        for i,n in enumerate(L):
            c=who(n)[0];w=WP[c][0];P=fr(n,c,w)[0 if i%2==0 else 3];clear();astage();skbody(n,P,w,n not in NM5)
            if n in hero4.WC:hero4.sigweap(n,P,0)
            render('/tmp/t/sk.png');m=Image.open('/tmp/t/sk.png');W.paste(m,(i%7*300-30,i//7*300-40),m)
        W.save('/tmp/t/skpv.png')
    if AQ[0]=='body':
        O='/tmp/sk';os.makedirs(O,exist_ok=True);exr(0,10);tx=f'/tmp/x_sk{os.getpid()}.exr'
        for n in AQ[1].split(','):
            c=who(n)[0]
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(fr(n,c,w)):
                    o=f'{O}/{n}_{j}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();skbody(n,P,w);shoot(o,tx,z0of(P))
        print('ALLDONE')
    if AQ[0]=='tav':
        sys.argv=['x','plain'];import tavern as T;from PIL import Image
        O='/tmp/tvf';T.texr(10);t=f'/tmp/x_st{os.getpid()}.exr'
        for n in AQ[1].split(','):
            c,g,s_=who(n)
            for k,P in enumerate(T.poses(c)):
                o=f'{O}/{c}_{"sk" if s_=="sk" else n+"sk"}_{k}'
                if os.path.exists(o+'_z.png'):continue
                clear();T.tlights();T.tcam(T.SPAN);EYE[0]=GL_.get(n,'#6ad8ff');old=g['arms'];g['arms']=T.mug
                try:g['act'](c,s_,P,'fist')
                finally:g['arms']=old
                shoot(o,t,8)
        print('ALLDONE')
