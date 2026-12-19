"""One skeleton for every hero: bones keep their length, elbows and knees are hinges, feet stay on the floor."""
import bpy,math,numpy as np
from mathutils import Euler
A=lambda*x:np.array(x,float)
nz=lambda v:v/max(1e-9,np.linalg.norm(v))
UA,FA=.385,.385                 # upper arm, forearm (to the middle of the fist)
TH_,SH_=.262,.262               # thigh, shin
SHO=.345,0,1.09;HIP=.165,0,.6;REACH=UA+FA-.012;FOLD=.2
def xf(P):
    m=np.array(Euler((P['lean'],P['roll'],math.radians(P['tw'])),'ZXY').to_matrix());return m,A(0,-P['lean']*.4,0)
def shoulder(s,H):
    """the collarbone lets the shoulder follow a long reach a little"""
    S=A(s*SHO[0],0,SHO[2]);d=H-S;n=np.linalg.norm(d);k=min(1,max(0,(n-.55)/.3));return S+nz(d)*A(.5,1,.8)*.1*k
def joint(a,c,l1,l2,pole):
    """the hinge between two bones of fixed length"""
    d=c-a;n=np.linalg.norm(d);u=d/max(n,1e-9);n=min(max(n,abs(l1-l2)+.02),l1+l2-1e-4);x=(l1*l1-l2*l2+n*n)/(2*n);h=math.sqrt(max(0,l1*l1-x*x));p=pole-u*(pole@u)
    if np.linalg.norm(p)<1e-4:p=np.cross(u,A(0,0,1))
    return a+u*x+nz(p)*h
def elbow(s,S,H,sw=0):
    """elbows hang down, out and behind; sw swings them round the line from shoulder to fist"""
    u=nz(H-S);up=max(0,(H[2]-S[2])/.6);pole=A(s*(.55+.5*up),.45-.1*up,-.85+.35*up);p=nz(pole-u*(pole@u));q=np.cross(u,p)*s;return joint(S,H,UA,FA,p*math.cos(sw)+q*math.sin(sw))
def clampH(s,H):
    S=shoulder(s,H);d=H-S;n=np.linalg.norm(d);return H if n<=REACH else S+d*(REACH/n)
def stance(P):
    st=P['step'];lg=P['leg']
    if lg=='run':return P['ft']
    st=st if st<0 else st*.9+.09;return {'std':((-.18,-st,0),(.18,st*.7,0)),'wide':((-.34,-st,0),(.34,st*.6,0)),'kneel':((-.2,-.3,0),(.2,.34,0)),'kick':((-.16,-.86,.8),(.18,.08,0)),'tuck':((-.18,-.2,.2),(.2,.14,.24)),'up':((-.18,0,0),(.2,-.4,.34))}[lg]
def leg(P):
    """per leg: hip, knee, ankle, toe, all in the frame of the feet"""
    M_,o=xf(P);hop=P['hop'];lg=P['leg'];out=[];hips=[M_@A(s*HIP[0],0,HIP[2])+o for s in(-1,1)];mid=(hips[0]+hips[1])/2;air=hop>.11 and lg!='run'
    for i,((x,y,up),H) in enumerate(zip(stance(P),hips)):
        s=-1 if i==0 else 1;free=lg=='tuck' or lg=='kick' and i==0 or lg=='up' and i==1
        if lg!='run':y+=mid[1]*.75;x+=mid[0]*.6
        if lg not in('run',) and not free:up=0 if air else -hop        # planted on the floor whatever the body does
        mx=TH_+SH_-.006;best=None
        if lg=='kick' and i==0:
            a=H+nz(A(x,y,up+.14)-H)*mx;out.append((H,joint(H,a,TH_,SH_,A(0,-.3,1)),a,a+A(0,-.06,.16)));continue
        if lg=='kneel' and i==1:                                        # back knee on the floor, toes tucked under
            k=A(x,y*.35+mid[1]*.25,.13-hop);k=H+nz(k-H)*TH_;a=k+nz(A(x-k[0],.9,.12))*SH_;out.append((H,k,a,a+A(0,.02,-.1)));continue
        for pt in range(0,75,5):                                        # the heel comes up only when the leg needs it
            r=math.radians(pt);toe=A(x,y-.13,up+.05);a=toe+A(0,.15*math.cos(r)-.0,.1+.17*math.sin(r));n=np.linalg.norm(a-H)
            if best is None or n<best[0]-1e-4:best=(n,a,toe)
            if n<=mx:best=(n,a,toe);break
        n,a,toe=best
        if n>mx:                                                       # still too far: take a shorter step
            lo,hi=0,1
            for _ in range(18):
                t=(lo+hi)/2;b=a+(A(H[0],H[1],a[2])-a)*t
                if np.linalg.norm(b-H)>mx:lo=t
                else:hi=t
            d=(A(H[0],H[1],a[2])-a)*hi;a=a+d;toe=toe+d
            if np.linalg.norm(a-H)>mx:b=H+nz(a-H)*mx;toe=toe+b-a;a=b
        if np.linalg.norm(a-H)<.2:a=H+nz(a-H)*.2
        out.append((H,joint(H,a,TH_,SH_,A(s*.12,-1,.15)),a,toe))
    return out
def arm(P,s):
    H=A(*P['r' if s<0 else 'l']);H=clampH(s,H);S=shoulder(s,H);return S,elbow(s,S,H,P.get('swr' if s<0 else 'swl') or 0),H
