"""Keeps fists, blades, bows and shields out of heads, chests, legs, each other and the floor. Writes poses.json, which every render reads."""
import sys,json,math;sys.path.insert(0,'/home/claude/art');AV=sys.argv[1:];sys.argv=['x']
import numpy as np
from scipy.optimize import minimize
import anim
from anim import WP,frames0
import ik as IK
from mathutils import Euler,Matrix
ROBE=('cleric','druid','wizard','sorcerer');PL=('knight','paladin','warden')
nz=lambda v:v/max(1e-9,np.linalg.norm(v))
def ell(p,c,r):q=(p-c)/r;k0=np.linalg.norm(q,axis=1);k1=np.linalg.norm(q/r,axis=1);return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(p,a,b,r):ab=b-a;t=np.clip(((p-a)@ab)/max(1e-9,ab@ab),0,1);return np.linalg.norm(p-(a+t[:,None]*ab),axis=1)-r
A=lambda*x:np.array(x,float)
def seg(a,b,ra,rb,n):t=np.linspace(0,1,n);return a+(b-a)*t[:,None],ra+(rb-ra)*t
def two(cls,w):return w=='greatsword' and cls!='warlock' or w=='axe' and cls=='barbarian'
def slx(d):
    n=A(-1,-.35,0);n=n-d*(n@d)
    if np.linalg.norm(n)<.25:n=A(0,0,1)-d*d[2]
    return np.cross(nz(n),d)
def build(cls,w,P,q):
    """sample points with a thickness: weapon (own hand excluded) and what else is carried"""
    R,L,D,LD,BU,BF=q['r'],q['l'],nz(q['d']),nz(q['ld']),q['bu'],q['bf'];W=[];hid=P.get('hide')
    def s(a,b,ra,rb=None,n=9,g='w',own=0):W.append((*seg(a,b,ra,ra if rb is None else rb,n),g,own))
    if w=='greatsword' and cls=='warlock':
        for z in(-.17,0,.17):s(R+D*.18+slx(D)*z,R+D*1.42+slx(D)*z,.04,n=10)
        s(R-D*.3,R-D*.1,.05,n=2)
    ln={'sword':1.22 if cls!='rogue' else 1.27,'greatsword':None if cls=='warlock' else 1.5}.get(w)
    if ln and not(hid and w=='sword'):s(R+D*.16,R+D*ln,.05,.03,14);s(R-D*.17,R-D*.1,.05,n=2)
    if w=='hammer' and not hid:s(R+D*.15,R+D*.6,.05);s(R+D*.66,R+D*.92,.23,n=4);s(R-D*.3,R-D*.14,.05,n=3)
    if w=='mace':s(R+D*.15,R+D*.5,.05);s(R+D*.55,R+D*.66,.22,n=2)
    if w=='axe':s(R+D*.15,R+D*.5,.05);s(R+D*.6,R+D*.95,.25,n=5);s(R-D*.45,R-D*.14,.05,n=4)
    if w=='dagger':s(R+D*.14,R+D*.72,.045);s(L+LD*.14,L+LD*.72,.045,g='v')
    if w=='spear' and not hid:s(R+D*.14,R+D*1.0,.05,n=10);s(R+D*1.0,R+D*1.3,.09,.03,3);s(R-D*.7,R-D*.14,.05,n=7)
    if w=='staff':
        if cls=='monk':s(R+D*.14,R+D*.85,.06);s(R-D*.85,R-D*.14,.06)
        else:s(R+D*.14,R+D*.85,.06);s(R+D*.95,R+D*1.1,.2,n=3);s(R-D*.75,R-D*.14,.05,n=7)
    if w=='wand':s(R+D*.1,R+D*.5,.05);s(R+D*.56,R+D*.6,.11,n=2)
    if w=='gizmo':c=L+A(0,-.12,.06);s(c+A(0,.25,0),c+A(0,-.6,.04),.13,n=8,g='v')
    if w=='bow':
        pts=[L+BU*(t*.8)+BF*(.12-.38*abs(t)**1.8) for t in np.linspace(-1,1,17)];W.append((np.array(pts),np.full(17,.05),'v',0))
        if P.get('pull'):
            for e in(pts[0],pts[-1]):s(e,e+(R-e)*.86,.015,n=12,g='v')
            dr=nz(L+BF*.1-R);s(R+dr*.14,R+dr*1.1,.02,n=8)
        else:s(pts[0],pts[-1],.012,n=15,g='v')
    sh=None
    if cls in PL and w!='greatsword':sh=L+A(.02,-.16,0)
    if sh is not None:
        wx,wz=(.31,.41) if cls=='knight' else(.4,.4);g=[sh+A(x*wx,.03,z*wz) for x in(-1,-.5,0,.5,1) for z in(-1,-.5,0,.5,1) if cls=='knight' or x*x+z*z<1.3];W.append((np.array(g),np.full(len(g),.05),'v',0))
    if cls=='warlock':W.append((np.array([L+A(0,-.08,0),L+A(0,-.26,0),L+A(0,-.42,0)]),A(.22,.2,.15),'v',0))
    if cls=='wizard' and w=='wand':c=L+A(.02,-.1,.22);W.append((np.array([c+A(x,0,z) for x in(-.26,0,.26) for z in(-.14,.05,.24)]),np.full(9,.05),'v',0))
    if cls=='cleric' and w=='mace':c=L+A(0,-.08,.1);W.append((np.array([c+A(x,0,z) for x in(-.17,0,.17) for z in(-.2,0,.2)]),np.full(9,.05),'v',0))
    if cls=='sorcerer':W.append((np.array([L+A(0,-.06,.2)]),A(.12),'v',0))
    return W,sh
def legs(cls,P):
    if cls in ROBE:return []
    o=[]
    for h,k,a,t in IK.leg(P):o+=[(h,k,.14),(k,a,.12),(a,t,.12)]
    return o
def xf(P):
    m=np.array(Euler((P['lean'],P['roll'],math.radians(P['tw'])),'ZXY').to_matrix());return m,A(0,-P['lean']*.4,0)
def pen(cls,w,P,q,m=.0,parts=None):
    """every overlap, as a list of depths"""
    out=[];R,L=q['r'],q['l'];W,sh=build(cls,w,P,q);M_,o=xf(P);Mi=M_.T;LGS=[((Mi@(a-o)),(Mi@(b-o)),r) for a,b,r in legs(cls,P)];two_=two(cls,w)
    SR,SL=IK.shoulder(-1,R),IK.shoulder(1,L);eR,eL=IK.elbow(-1,SR,R,q['swr']),IK.elbow(1,SL,L,q['swl']);fa=.12 if cls in ROBE else .1
    def body(p,r,k,lg=1,hd=.0):
        g=[('head',ell(p,A(0,-.03,1.56),A(.44,.43,.45)+hd)),('chest',ell(p,A(0,0,.9),A(.35,.29,.37)))]
        g.append(('robe' if cls in ROBE else 'skirt',cap(p,A(0,0,.1),A(0,0,.42),.43) if cls in ROBE else ell(p,A(0,0,.56),A(.36,.36,.2))))
        if cls in ROBE:g.append(('robe',cap(p,A(0,0,.5),A(0,0,.8),.31)))
        if lg:g+=[('leg',cap(p,a,b,c)) for a,b,c in LGS]
        if cls in PL+('rogue',) and k in('weapon','offhand'):g+=[('pauldron',ell(p,A(x,0,1.13),A(.2,.2,.18))) for x in(-.4,.4)]
        if cls=='ranger':g.append(('quiver',cap(p,A(-.12,.3,.75),A(-.3,.36,1.35),.14)))
        for n,d in g:out.extend((k+'>'+n,float(v)) for v in np.maximum(0,r+m-d))
    if w=='lute':
        c=q['lu'];d=nz(A(*(P.get('lud') or(1,-.05,.45))));W=W+[(np.array([c+A(x,0,z) for x in(-.22,0,.22) for z in(-.26,0,.26)]),np.full(9,.1),'l',0),(np.array([c+d*t for t in(.3,.4,.5,.6,.85,.95)]),np.full(6,.05),'l',0)]
        for H in(R,):out.append(('fist>lute',max(0,.1+m-float(ell(H[None],c,A(.27,.14,.33))[0]))))
        out.extend(('arm>lute',float(v)) for v in np.maximum(0,fa+m-ell(seg(eR,eR+(R-eR)*.8,fa,fa,4)[0],c,A(.26,.12,.32))))
    for p,r,g,_ in W:
        if g=='l':body(p,r,'lute',lg=0);continue
        body(p,r,'weapon' if g=='w' else 'offhand')
        # the other arm, the other fist
        if g=='w':
            if not two_ and not(w=='staff' and cls=='monk'):
                for a,b,c in((SL+(eL-SL)*.4,eL,fa),(eL,L,fa)):out.extend(('weapon>arm',float(v)) for v in np.maximum(0,r+m-cap(p,a,b,c)))
            if sh is not None:out.extend(('weapon>shield',float(v)) for v in np.maximum(0,r+m-ell(p,sh,A(.36 if cls=='knight' else .42,.07,.43))))
        else:
            if w!='bow' or not P.get('pull'):
                for a,b,c in((SR+(eR-SR)*.4,eR,fa),(eR,R,fa)):out.extend(('offhand>arm',float(v)) for v in np.maximum(0,r+m-cap(p,a,b,c)))
        z=(p@M_.T+o)[:,2]+P['hop'];out.extend(('floor',float(v)) for v in np.maximum(0,r*.6-z))
    if w=='dagger':
        a,b=W[0][0],W[1][0];d=np.linalg.norm(a[:,None]-b[None],axis=2);out.extend(('blades',float(v)) for v in np.maximum(0,.1+m-d.min(1)))
    fr=.115
    for H,e,S in((R,eR,SR),(L,eL,SL)):
        body(np.array([H]),np.array([fr]),'fist');body(*seg(e+(H-e)*.35,H,fa,fa,4),'arm',lg=0)
        n=min(e[2],9);body(np.array([e]),A(.09),'elbow',lg=0);body(*seg(S+(e-S)*.55,e,.1,.1,3),'arm',lg=0)
    if not two_ and w not in('lute',) and not(w=='staff' and cls=='monk'):out.append(('fists',max(0,.21+m-np.linalg.norm(R-L))))
    return out
KEY=('r','l','d','ld','bu','bf','lu','swr','swl')
def start(P):
    q={k:A(*P[k]) for k in('r','l','d')};q['ld']=A(*(P.get('ld') or P['d']));q['bu']=A(*(P.get('bu') or(0,0,1)));q['bf']=A(*(P.get('bf') or(0,-1,0)));q['lu']=A(*(P.get('lu') or(-.12,-.38,.85)));q['swr']=q['swl']=0.;return q
def solve(cls,w,P):
    q0=start(P);tw=two(cls,w);mst=w=='staff' and cls=='monk';dq=w=='dagger';bw=w=='bow'
    if bw:# a proper draw: bow arm out and canted so the string clears the face, string hand to the cheek
        q0['bu']=nz(q0['bu'])
        if P.get('pull'):
            nock=P['r'][1]<-.3;q0['l']=A(.02,-.8,1.14);q0['r']=A(-.1,-.5,1.1) if nock else A(-.33,-.24,1.16);q0['bu']=nz(A(-.75,0,.66));q0['bf']=A(0,-1,.02)
            if P['leg']=='kneel':q0['r']=A(-.3,-.3,1.05);q0['l']=A(.02,-.66,1.42);q0['bf']=A(0,-.8,.6)
        elif P['fx'] or P['l'][1]<-.8:q0['bu']=nz(A(-.75,0,.66));q0['l']=A(.02,-.8,1.14)
        if cls=='bard' and q0['l'][1]<-.7:q0['l']=q0['l']+A(0,0,.08)
    if w=='lute':q0['lu']=q0['lu']+A(0,-.08,0)
    if tw:q0['l']=q0['r']+nz(q0['d'])*((q0['l']-q0['r'])@nz(q0['d']))
    lt=w=='lute'
    fv=['r']+([] if tw or mst or lt else['l'])+['d']+(['ld'] if dq else[])+(['bu'] if bw else[])+(['lu'] if lt else[]);nv=len(fv)*3;lud=nz(A(*(P.get('lud') or(1,-.05,.45))))
    off=q0['l']-q0['r'];k=off@nz(q0['d'])
    def un(x):
        q=dict(q0)
        for i,n in enumerate(fv):q[n]=x[i*3:i*3+3]
        for n in('d','ld','bu'):
            if n in fv:q[n]=nz(q[n])*(np.linalg.norm(q0[n]) if n!='d' else 1)
        q['swr'],q['swl']=float(np.clip(x[nv],-1.1,1.1)),float(np.clip(x[nv+1],-1.1,1.1))
        if tw or mst:q['l']=q['r']+nz(q['d'])*k
        if lt:q['l']=q['lu']+lud*.7+A(0,-.03,-.02)
        if bw:q['bf']=nz(q0['bf']-nz(q['bu'])*(q0['bf']@nz(q['bu'])))
        return q
    q0n=dict(q0);x0=np.concatenate([nz(q0[n]) if n in('d','ld') else q0[n] for n in fv]+[[0.,0.]])
    def f(x,m=.02):
        q=un(x);c=sum((v*10)**2 for _,v in pen(cls,w,P,q,m));
        for s_,H in((-1,q['r']),(1,q['l'])):
            S=IK.shoulder(s_,H);n=np.linalg.norm(H-S);c+=400*max(0,n-IK.REACH)**2+60*max(0,.27-n)**2
            e=IK.elbow(s_,S,H,q['swr' if s_<0 else 'swl']);a=nz(H-e)   # wrists only bend so far
            if not(w=='bow' or lt):
                dd=nz(q['d'] if s_<0 else q['ld'])
                if s_<0 or w=='dagger':c+=1.2*max(0,-.45-dd@a)**2+(2*max(0,.15-dd@a)**2 if w in('dagger','wand') else 0)
        c+=.02*(x[nv]**2+x[nv+1]**2)+5*(max(0,abs(x[nv])-1.1)**2+max(0,abs(x[nv+1])-1.1)**2)
        dx=x-x0;g=0
        for i,n in enumerate(fv):g+=(.5 if n in('r','l') else .9)*(dx[i*3:i*3+3]@dx[i*3:i*3+3])
        return c+g*.35
    best=None;rng=np.random.default_rng(7)
    for t in range(5):
        r=minimize(f,x0+(0 if t==0 else rng.normal(0,.09*t**.5,len(x0))),method='L-BFGS-B',options=dict(maxiter=120))
        if best is None or r.fun<best.fun-1e-6:best=r
        if t==1 and best.fun<.03:break
    return un(best.x),best.fun
def tot(l):return max([v for _,v in l] or[0])
def job(a):
    c,j,w=a;res={};st=[]
    for k,P in enumerate(frames0(c,w)):
        q0=start(P);b=pen(c,w,P,q0);q,_=solve(c,w,P);e=pen(c,w,P,q);B,E=tot(b),tot(e)
        by=lambda l:sorted({n:round(max(v for m,v in l if m==n),3) for n,_ in l if max(v for m,v in l if m==n)>.02}.items(),key=lambda x:-x[1])[:3]
        rr=max(np.linalg.norm(q[n]-IK.shoulder(z,q[n])) for n,z in(('r',-1),('l',1)));e=e+[('reach',max(0,rr-IK.UA-IK.FA))];E=tot(e);st.append((c,w,k,round(B,3),by(b),round(E,3),by(e)))
        ch=max(np.abs(q[n]-q0[n]).max() for n in('r','l'))
        res[k]={n:[round(float(v),4) for v in q[n]] if n[:2]!='sw' else round(q[n],4) for n in KEY}
    return f'{c}_{w}',res,st
if __name__=='__main__':
    import multiprocessing as mp
    J=[(c,j,w) for c in WP for j,w in enumerate(WP[c]) if not AV or c in AV[0].split(',')]
    with mp.get_context('fork').Pool(2) as p:X=p.map(job,J,1)
    try:out=json.load(open('/home/claude/art/poses.json'))
    except Exception:out={}
    for n,r,_ in X:out[n]=r
    json.dump(out,open('/home/claude/art/poses.json','w'));S=[s for x in X for s in x[2]]
    b=[s for s in S if s[3]>.03];e=[s for s in S if s[5]>.03];print('frames',len(S),'clipping before',len(b),'after',len(e),'worst before',max(s[3] for s in S),'after',max(s[5] for s in S))
    import collections;C=collections.Counter(n for s in b for n,_ in s[4]);print(C.most_common(12))
    for s in sorted(e,key=lambda s:-s[5])[:40]:print(s)
