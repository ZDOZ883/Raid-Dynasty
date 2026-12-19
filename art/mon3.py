"""Monsters: the same six poses' idle, windup, strike and recover, plus an eight-pose walk with feet that plant and lift."""
import sys,re;sys.path.insert(0,'/home/claude/art')
src=open('mons2.py').read()
src=src.replace("b.limb((x,0,.5),(x,y,.13),.14*fat**.5,.11*fat**.5,S);b.ball((x,y-.08,.09),(.14,.2,.1),S)","u_=LZ(pose,0 if x<0 else 1);b.limb((x,0,.5),(x,y*.5-.07-.5*u_,.32+.5*u_),.14*fat**.5,.125*fat**.5,S);b.limb((x,y*.5-.07-.5*u_,.32+.5*u_),(x,y,.13+u_),.125*fat**.5,.11*fat**.5,S);b.ball((x,y-.08,.09+u_),(.14,.2,.1),S)")
src=src.replace("b.limb((x,y,.6),(x,y+QF(pose,f,x,y),.12),.13,.08,S);b.ball((x,y+QF(pose,f,x,y)-.06,.09),(.1,.15,.08),K)","u_=QZ(pose,x,y);b.limb((x,y,.6),(x,y+QF(pose,f,x,y),.12+u_),.13,.08,S);b.ball((x,y+QF(pose,f,x,y)-.06,.09+u_),(.1,.15,.08),K)")
assert 'LZ(pose,' in src and 'QZ(pose,' in src
H='''
PH=[0.0];SM=.34;SQ=.3
def _f(p,S):
    p%=1
    if p<.5:return -S+4*S*p,0
    q=(p-.5)*2;e=q*q*(3-2*q);return S-2*S*e,.2*math.sin(math.pi*q)
_arms,_LY,_PV,_FL=arms3,LY,PV,FL
def W_(p):return p[:4]=='walk'
def LY(p,i,v):return _f(PH[0]+.5*i,SM)[0] if W_(p) else _LY(p,i,v)
def LZ(p,i):return _f(PH[0]+.5*i,SM)[1] if W_(p) else 0
def qp(x,y):return PH[0]+(0 if (x>0)==(y>0) else .5)
_QF=QF
def QF(p,f,x,y):return _f(qp(x,y),SQ)[0] if W_(p) else _QF(p,f,x,y)
def QZ(p,x,y):return _f(qp(x,y),SQ)[1] if W_(p) else 0
def PV(p,v):return abs(v)*(.3+.12*math.cos(4*math.pi*PH[0])) if W_(p) else _PV(p,v)
def FL(p):return .02+.36*math.cos(2*math.pi*PH[0]) if W_(p) else _FL(p)
def arms3(pose,a=1):
    if not W_(pose):return _arms(pose,a)
    c=(1+math.cos(2*math.pi*PH[0]))/2;A=_arms('walkB');B_=_arms('walkA');return tuple(x.lerp(y,c) for x,y in zip(A,B_))
'''
i=src.index("def eyes(");src=src[:i]+H+src[i:]
import types
m=types.ModuleType('mons2');m.__file__='mons2.py';sys.modules['mons2']=m;exec(compile(src,'mons2x','exec'),m.__dict__)
c=open('creatures.py').read()
a="b.limb((x,y,h),(x*1.08,y+q*.4+.06,h*.5),r*1.15,r,S);b.limb((x*1.08,y+q*.4+.06,h*.5),(x,y+q,.08),r,r*.75,S);b.ball((x,y+q-.06,.07)";assert a in c
c=c.replace(a,"u_=QZ(pose,x,y);b.limb((x,y,h),(x*1.08,y+q*.4+.06-u_*.4,h*.5+u_*.5),r*1.15,r,S);b.limb((x*1.08,y+q*.4+.06-u_*.4,h*.5+u_*.5),(x,y+q,.08+u_),r,r*.75,S);b.ball((x,y+q-.06,.07+u_)").replace("from mons2 import *","from mons2 import *\nfrom mons2 import _f")
# legs of the armored and winged ones lift too
c=re.sub(r"y=LY\(pose,i,(\[[^\]]*\]\[i\])\);b\.limb\(\(([^()]*)\),\(([^()]*),y,\.(\d+)\),",r"y=LY(pose,i,\1);uu=LZ(pose,i);b.limb((\2),(\3,y,.\4+uu),",c)
c=re.sub(r"(uu=LZ\(pose,i\);b\.limb\([^;]*;)b\.ball\(\(([^()]*),y-\.(\d+),\.(\d+)\)",r"\1b.ball((\2,y-.\3,.\4+uu)",c)
M3=types.ModuleType('creatures');M3.__file__='creatures.py';sys.modules['creatures']=M3;exec(compile(c,'creaturesx','exec'),M3.__dict__)
g=M3.__dict__
from creatures import *
import os
def pose(n,k,yaw=-48):
    b=B();big=n in BOSS2
    if k<4:p=('idle','wind','hit','rec')[k]
    else:ph=(k-4)/8;m.PH[0]=ph;p='walkA' if math.cos(2*math.pi*ph)>=0 else 'walkB';yaw-=16
    ALLM[n](b,p);b.root.rotation_euler=(0,0,math.radians(yaw));l=b.root.location;s=b.root.scale
    dx,dz,sx,sz={'idle':(0,0,1,1),'wind':(.14,0,1.05,.93),'hit':(-.2,0,.98,1.04),'rec':(-.12,0,1.04,.95)}.get(p,(0,0,1,1))
    if k>=4:dz=-.02+.045*abs(math.sin(2*math.pi*m.PH[0]))*(1.3 if big else 1);b.root.rotation_euler[1]=.035*math.sin(2*math.pi*m.PH[0])
    b.root.location=(l.x+dx,l.y,l.z+dz);b.root.scale=(s.x*sx,s.y*sx,s.z*sz)
if __name__=='__main__':
    O='/tmp/m3';os.makedirs(O,exist_ok=True);reset();setup(240,240,22);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1;L=sys.argv[1].split(',') if len(sys.argv)>1 else list(ALLM)
    for n in L:
        r=420 if n in BOSS2 else 240;sc.render.resolution_x=sc.render.resolution_y=r
        for k in range(12):
            o=f'{O}/{n}_{k:02d}.png'
            if os.path.exists(o):continue
            clear();mstage(n);pose(n,k);render(o)
    print('ALLDONE')
