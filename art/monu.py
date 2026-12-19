"""The monuments: six places on the tavern wall, three ranks each, painted in the same room, light and angle."""
import sys;Q0=sys.argv[1:];sys.argv=['x','none_']
src=open('/home/claude/art/room.py').read().split("\nfor n in Q or(")[0]
a=src.index("    # things people put on walls");c=src.index("    for x,h,c in((-.9,.22");src=src[:a]+src[c:]          # clear the wall: banners, shield, swords
a=src.index("    # ring of candles overhead");c=src.index("def table()");src=src[:a]+src[c:]
exec(src)
from math import sin,cos,pi,tau
G1=lambda:M('#e8b23a',.95,.25);BR=lambda:M('#b5823a',.9,.35);IR=lambda:M('#4a4340',.75,.5);WO=lambda c='#5a3319':M(c,0,.7);ST=lambda:M('#c9d0d8',.95,.28)
Z0=V((0,0,0))
def skull(b,t):
    s=[.62,.8,1.0][t-1];o=V((0,3.12,2.66 if t<3 else 2.62));bn=M('#e4d6b8' if t<3 else '#d8c8a2',0,.6);dk=M('#1c120e',0,.9);hn=M('#7a6248' if t==1 else '#4a3628',0,.5);P=lambda x,y,z:o+V((x,y,z))*s
    b.box(o+V((0,.2,-.02)),(1.0*s+.2,.12,1.05*s),WO('#5a3319'),bev=.05)
    if t>1:
        for x,z in((-1,1),(1,1),(-1,-1),(1,-1)):b.ball(o+V((x*(.5*s+.03),.12,-.02+z*(.52*s-.07))),.045,G1())
    b.ball(P(0,0,.18),(.3*s,.26*s,.25*s),bn);b.ball(P(0,-.18,-.02),(.2*s,.3*s,.15*s),bn);b.ball(P(0,-.36,-.12),(.155*s,.2*s,.115*s),bn)
    b.ball(P(0,-.2,-.27),(.15*s,.3*s,.05*s),bn,rot=(.25,0,0))
    for i in range(3+t):b.cone(P(0,-.2+.09*i,.28+.03*i),P(0,-.26+.12*i,.42+.06*i),.04*s,.003,bn,seg=10)
    b.ball(P(0,-.42,-.06),(.2*s,.16*s,.07*s),bn)
    for q in(-1,1):
        b.ball(P(q*.175,-.17,.17),(.1*s,.09*s,.055*s),dk,rot=(0,-q*.5,0));b.ball(P(q*.17,-.2,.27),(.13*s,.1*s,.04*s),bn,rot=(0,-q*.55,0));b.cone(P(q*.27,-.1,.0),P(q*.42,-.02,-.1),.05*s,.004,bn,seg=10);b.cone(P(q*.2,-.1,-.16),P(q*.33,-.04,-.3),.045*s,.004,bn,seg=10)
        if t==3:b.ball(P(q*.175,-.24,.17),(.05*s,.03*s,.03*s),M('#ff5a1a',0,.3,5),rot=(0,-q*.5,0))
        b.ball(P(q*.055,-.535,-.09),(.03*s,.03*s,.025*s),dk)
        pts=[P(q*.2,.02,.33),P(q*.38,.0,.46),P(q*.52,-.06,.48),P(q*.62,-.16,.42)] if t==1 else [P(q*.2,.02,.33),P(q*.42,.02,.5),P(q*.62,-.04,.5),P(q*.72,-.16,.34),P(q*.68,-.28,.18)]
        for i in range(len(pts)-1):r=lambda k:(.085-.075*k/(len(pts)-1))*s;b.limb(pts[i],pts[i+1],r(i),r(i+1),hn)
        if t>1:b.tor(P(q*.25,.02,.365),.085*s,.02*s,G1(),dirz=V((q*.8,0,.55)));b.limb(P(q*.24,.0,.1),P(q*.5,.04,.06),.05*s,.012,hn)
        for i in range(4):b.cone(P(q*(.06+.025*i),-.5+.09*i,-.18),P(q*(.06+.025*i),-.5+.09*i,-.34 if i==1 else -.27),.024*s,.002,M('#f6eeda',0,.4),seg=10)
def window(b,t):
    cx,w,h,z0,y=-1.26,.6,1.12,2.0,3.98;A=lambda x:z0+h-w/2+math.sqrt(max(0,(w/2)**2-x*x));fr=[IR(),BR(),G1()][t-1]
    C=dict([(1,['#6f93b8','#86a9c8','#5b7ea6']),(2,['#3f74c4','#4f9a5c','#c94f3a','#4a86d0']),(3,['#3a78e0','#38a868','#e0483a','#8a52d0'])])[t];e=[2,4,7][t-1];n=5;d=w/n
    for i in range(n):
        for k in range(11):
            x=(i+.5)*d-w/2;z=z0+(k+.5)*h/11
            if z>A(x)-.02:continue
            r=math.hypot(x,z-(z0+.7));c=C[(i*2+k*3+(i*k)%2)%len(C)]
            if t>1 and r<.2:c='#ffd24a' if r<.11 else '#ff9a3a'
            if t==3 and .2<=r and (abs(x)<.07 or abs(z-z0-.7)<.06):c='#fff0b0'
            b.box((cx+x,y,z),(d-.016,.03,h/11-.014),M(c,0,.3,e),bev=.004)
    a=[V((cx-w/2,y-.05,z0))]+[V((cx+w/2*cos(pi-q*pi/12),y-.05,z0+h-w/2+w/2*sin(q*pi/12))) for q in range(13)]+[V((cx+w/2,y-.05,z0))];th=[.035,.045,.055][t-1]
    b.path(a,th,th,fr);b.box((cx,y-.1,z0-.02),(w+.2,.2,.08),WO(),bev=.02)
    if t>1:b.ball((cx,y-.1,z0+h+.03),(.07,.05,.07),fr)
    if t==3:
        for q in(-1,1):b.ball((cx+q*w/2,y-.1,z0+h-w/2),(.055,.04,.055),fr);b.cone((cx+q*.24,y-.14,z0+.02),(cx+q*.24,y-.14,z0+.15),.04,.035,M('#f0e2c0',0,.6));b.ball((cx+q*.24,y-.14,z0+.2),(.022,.022,.045),M('#ffd070',0,.3,10))
def clock(b,t):
    cx,y,zc=1.27,3.8,2.62;m=[WO('#6b3f20'),BR(),G1()][t-1]
    if t<3:
        b.box((cx,y+.06,zc-.1),(.56,.2,1.0+.1*t),WO('#5a3319'),bev=.03);b.cone((cx,y+.06,zc+.4+.05*t),(cx,y+.06,zc+.62+.05*t),.4,.02,WO('#4a2815'),seg=4,smooth=False)
        b.cone((cx,y-.02,zc+.08),(cx,y-.09,zc+.08),.25,.25,M('#efe2c4',0,.6),seg=40);b.tor((cx,y-.08,zc+.08),.25,.035,m,rot=(1.57,0,0))
        for i in range(12):q=i*tau/12;b.ball((cx+.19*sin(q),y-.1,zc+.08+.19*cos(q)),.014,M('#3a2416'))
        b.limb((cx,y-.11,zc+.08),(cx-.07,y-.11,zc+.18),.014,.01,M('#2a1a12'));b.limb((cx,y-.11,zc+.08),(cx+.12,y-.11,zc+.14),.01,.007,M('#2a1a12'))
        b.box((cx,y-.045,zc-.4),(.3,.02,.36),M('#1c120d',0,1),bev=.01);b.limb((cx+.02,y-.06,zc-.24),(cx+.05,y-.06,zc-.46),.01,.01,m);b.ball((cx+.05,y-.07,zc-.48),(.055,.025,.055),m)
        if t==2:
            for x,z,r in((-.3,-.5,.14),(.31,-.36,.11),(-.31,.2,.09)):
                b.tor((cx+x,y-.06,zc+z),r,.03,BR(),rot=(1.57,0,0))
                for i in range(8):q=i*tau/8;b.box((cx+x+(r+.035)*cos(q),y-.06,zc+z+(r+.035)*sin(q)),(.045,.05,.04),BR(),rot=(0,-q,0),bev=.005)
                b.limb((cx+x-r,y-.06,zc+z),(cx+x+r,y-.06,zc+z),.013,.013,BR())
    else:                                                   # an orrery that keeps its own time
        y=3.55;zc=2.66;b.box((cx,y+.3,zc-.02),(.66,.1,1.3),M('#22304f',0,.6),bev=.04)
        for q in(-1,1):b.limb((cx+q*.33,y+.24,zc-.66),(cx+q*.33,y+.24,zc+.62),.03,.03,m)
        for q in(-1,1):b.limb((cx-.33,y+.24,zc+q*.64),(cx+.33,y+.24,zc+q*.64),.03,.03,m)
        for i in range(16):b.ball((cx+R.uniform(-.28,.28),y+.24,zc+R.uniform(-.55,.55)),.011,M('#fff2c0',0,.3,14))
        b.ball((cx,y,zc),.105,M('#ffc84a',0,.3,14))
        for r,c,p,k,a in((.2,'#8fd0ff',.06*.6,.8,.35),(.29,'#e8795a',.045,2.6,-.4),(.385,'#8fe0a0',.06,4.4,.15)):
            n=V((sin(a),-.75,cos(a)*.6)).normalized();b.tor((cx,y,zc),r,.013,m,dirz=n);u=n.cross(V((0,1,0))).normalized();v=n.cross(u);b.ball(V((cx,y,zc))+(u*cos(k)+v*sin(k))*r,p,M(c,0,.35,4))
        b.cone((cx,y+.05,zc-.62),(cx,y,zc-.1),.1,.02,m)
def tapestry(b,t):
    cx,y=-2.52,3.78;w,h=[(1.0,1.62),(1.12,1.8),(1.2,1.92)][t-1];top=3.74;c=['#2f6040','#3a2a68','#1c2850'][t-1];cl=M(c,0,.95);m=[WO('#6b3f20'),BR(),G1()][t-1]
    b.limb((cx-w/2-.1,y-.03,top),(cx+w/2+.1,y-.03,top),.04,.04,m)
    for q in(-1,1):b.ball((cx+q*(w/2+.12),y-.03,top),.06,m)
    n=14
    for i in range(n):b.box((cx-w/2+(i+.5)*w/n,y-.018*cos(i*1.7),top-h/2),(w/n+.012,.035,h+.03*cos(i*1.7)),cl,bev=.01)
    g=M('#d9b45a',.3,.6) if t<3 else M('#ffdf8a',0,.4,5);f=y-.05
    for q in(-1,1):b.box((cx+q*(w/2-.06),f,top-h/2),(.025,.02,h-.06),g,bev=0)
    b.box((cx,f,top-h+.07),(w-.1,.02,.025),g,bev=0)
    zc=top-h*.5
    # the tree of names
    b.limb((cx,f,zc-.5),(cx,f,zc),.045,.032,g);lf=['#8fbf6a','#c9a0ff','#9fd8ff'][t-1];L=M(lf,0,.6,0 if t<3 else 8)
    for q in(-1,1):
        b.path([V((cx,f,zc-.5)),V((cx+q*.12,f,zc-.56)),V((cx+q*.22,f,zc-.6))],.028,.01,g)
        for dz,dx,up in((-.2,.26,.16),(-.02,.3,.24),(.0,.14,.42)):
            e=V((cx+q*dx,f,zc+dz+up));b.path([V((cx,f,zc+dz)),V((cx+q*dx*.6,f,zc+dz+up*.45)),e],.024,.01,g);b.ball(e,(.055,.02,.055),L);b.ball(e+V((q*.07,0,-.06)),(.04,.02,.04),L);b.ball(e+V((-q*.03,0,.07)),(.04,.02,.04),L)
    b.ball((cx,f,zc+.5),(.06,.02,.06),L);b.limb((cx,f,zc),(cx,f,zc+.45),.03,.012,g)
    if t>1:
        for i in range(12):x=cx-w/2+(i+.5)*w/12;b.cone((x,y-.02,top-h),(x,y-.02,top-h-.1),.03,.018,M('#d9b45a',.3,.6),seg=8)
    if t==3:
        for i in range(22):b.ball((cx+R.uniform(-.48,.48),f,top-R.uniform(.12,h-.16)),R.uniform(.007,.014),M('#e8f4ff',0,.3,16))
def lamp(b,t):
    o=V((0,1.2,4.05))
    if t<3:
        m=IR() if t==1 else BR();b.tor(o,1.05,.055,m);rs=[(1.05,12,0)]+([(.0,0,0)] if t==1 else [(.62,7,.2)])
        if t==2:b.tor(o+V((0,0,.12)),.62,.04,m)
        for r,n,dz in rs:
            for i in range(n):
                a=i*tau/n+.13;p=o+V((r*cos(a),r*sin(a),.07+dz*.6));b.cone(p+V((0,0,-.02)),p+V((0,0,.02)),.07,.08,m);b.cone(p,p+V((0,0,.2)),.045,.045,M('#f0e2c0',0,.6));b.ball(p+V((0,0,.27)),(.032,.032,.065),M('#ffd070',0,.3,12))
                if t==2 and r>1 :b.cone(p+V((0,0,-.1)),p+V((0,0,-.26)),.035,.004,M('#cfeaff',0,.1,3),seg=6,smooth=False);b.limb(p+V((0,0,-.02)),p+V((0,0,-.1)),.006,.006,m)
        for s in range(4):a=s*tau/4+.4;b.limb(o+V((cos(a),sin(a),0)),(0,1.2,5.2),.016,.016,IR())
        for i in range(8 if t==1 else 0):a=i*tau/8;b.tor(o+V((1.05*cos(a),1.05*sin(a),-.1)),.05,.012,m,rot=(1.57,0,a))
    else:
        m=M('#e6ecf4',.9,.25)
        b.tor(o,1.1,.035,m);b.tor(o,.7,.028,m,dirz=V((.12,.1,1)))
        for i in range(13):
            a=i*tau/13;r=1.1 if i%2 else .72;p=o+V((r*cos(a),r*sin(a),-.02-.07*(i%3)));c=['#bfe6ff','#fff6d0','#d8ccff'][i%3]
            b.ball(p,.06,M(c,0,.2,26));b.limb(p+V((0,0,.06)),V((p.x,p.y,4.05)),.005,.005,m)
            for q in range(4):d=V((cos(q*pi/2),0,sin(q*pi/2)));b.cone(p,p+d*.15,.018,.001,M(c,0,.2,16),seg=6)
        for s in range(4):a=s*tau/4+.4;b.limb(o+V((1.1*cos(a),1.1*sin(a),0)),(0,1.2,5.2),.01,.01,m)
def aegis(b,t):
    cx,y,z=2.52,3.72,2.92
    if t==1:
        for q in(-1,1):
            p,e=V((cx-q*.46,y+.06,z-.72)),V((cx+q*.42,y+.06,z+.6));b.limb(p,e,.028,.028,WO('#7a4a26'));d=(e-p).normalized();b.cone(e,e+d*.24,.06,.002,ST(),seg=4,smooth=False)
        b.ball((cx,y,z-.05),(.43,.1,.43),M('#7a2f26',0,.7));b.tor((cx,y-.03,z-.05),.42,.04,IR(),rot=(1.57,0,0));b.ball((cx,y-.09,z-.05),(.11,.08,.11),ST())
        for i in range(8):a=i*tau/8;b.ball((cx+.42*cos(a),y-.07,z-.05+.42*sin(a)),.024,ST())
        return
    w,h=(.5,.72) if t==2 else (.58,.84);body=M('#2d4f8a' if t==2 else '#26303f',.35,.45);rm=BR() if t==2 else G1();N=16
    ed=lambda v:w*(1 if v<.42 else math.sqrt(max(0,1-((v-.42)/.6)**2)))
    N=60
    for i in range(N):
        v=(i+.5)/N*1.02;e=ed(v);zz=z+h-v*h*2;b.box((cx,y,zz),(e*2,.08,h*2.2/N),body,bev=0)
    pts=[]
    for s in(1,-1):
        L=[V((cx+s*ed(v),y-.07,z+h-v*h*2)) for v in [0,.2,.42]+[.42+.6*sin(i*pi/28) for i in range(1,15)]];b.path(L,.042,.042,rm)
    b.limb((cx-w,y-.07,z+h),(cx+w,y-.07,z+h),.042,.042,rm)
    if t==2:
        for q in(-1,1):
            b.limb((cx-q*.62,y+.1,z-.7),(cx+q*.62,y+.1,z+.62),.035,.02,ST());b.box((cx-q*.46,y+.08,z-.53),(.24,.07,.06),G1(),rot=(0,-q*.82,0))
        b.limb((cx,y-.12,z+.5),(cx,y-.12,z-.45),.04,.04,rm);b.limb((cx-.3,y-.12,z+.18),(cx+.3,y-.12,z+.18),.04,.04,rm);b.ball((cx,y-.13,z+.18),.09,M('#c93f2b',.2,.2))
    else:
        g=M('#7fe0ff',0,.3,11);b.tor((cx,y-.11,z+.12),.27,.024,g,rot=(1.57,0,0));b.ball((cx,y-.12,z+.12),(.1,.06,.1),M('#c8f4ff',0,.2,18))
        for i in range(8):
            a=i*tau/8+.2;p=V((cx+.27*cos(a),y-.12,z+.12+.27*sin(a)));b.limb(p,p+V((cos(a)*.1,0,sin(a)*.1)),.016,.006,g)
        for q in(-1,1):b.path([V((cx+q*.1,y-.12,z-.22)),V((cx+q*.24,y-.12,z-.32)),V((cx+q*.1,y-.12,z-.44)),V((cx,y-.12,z-.6))],.015,.015,g)
        for q in(-1,1):
            for i in range(4):b.limb((cx+q*(w-.02),y+.04,z+.5-.13*i),(cx+q*(w+.26-.04*i),y+.04,z+.74-.19*i),.05,.012,G1())
PARTS=dict(wyrm=skull,glass=window,clock=clock,names=tapestry,stars=lamp,aegis=aegis)
if __name__=='__main__':
    t=int(Q0[0]);smp=int(Q0[1]);R=random.Random(5);reset();setup(W_,H_,smp,False,world='#4a3a44',ws=.35);stage()
    if t==3:light('POINT',(-1.26,3.5,2.7),9,'#a0c8ff',.2);light('POINT',(2.52,3.1,3.0),7,'#8fe0ff',.2)
    back();R=random.Random(9);b=B()
    for k in PARTS:PARTS[k](b,t)
    render(f'/tmp/t/mon_{t}.png');print('MONOK')
