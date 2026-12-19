import scenes,more
from creatures import *
from scenes import B,R,torch,pillar,wcol,look
import more as _m
scenes=_m.scenes
def gearw(b,x,y,z,r,n,c,ph=0):
    m=M(c,.8,.45);b.cone((x,y,z),(x,y-.16,z),r,r,m,40);b.cone((x,y-.16,z),(x,y-.2,z),r*.72,r*.72,M('#3a3038',.6,.6),40);b.cone((x,y-.2,z),(x,y-.3,z),r*.28,r*.28,M('#c88a3a',.9,.3),24)
    for i in range(n):a=ph+i*math.tau/n;b.box((x+r*1.06*math.cos(a),y-.08,z+r*1.06*math.sin(a)),(r*.24,.16,r*.2),m,rot=(0,-a,0),bev=.03)
    for i in range(5):a=ph+i*math.tau/5;b.box((x+r*.48*math.cos(a),y-.22,z+r*.48*math.sin(a)),(r*.5,.08,r*.12),m,rot=(0,-a,0),bev=.02)
def spire(b):
    wcol('#7f98d0',.42);scenes.room(b,['#8089a6','#8d96b4','#737c99'],['#6a7494','#76809f','#5f6988'],wall=False,seed=21);scenes.light('AREA',(-4,-5,8),430,'#d8e4ff',4)
    b.box((0,9.5,4),(44,.2,14),M('#39496f',0,1,.45));R.seed(5)
    for i in range(46):
        x=R.uniform(-12,12);z=R.uniform(1.6,8);s=R.uniform(.7,1.7)
        for q in(-16.32,0,16.32):
            if abs(x+q)<13:b.ball((x+q,8.8-R.uniform(0,.9),z),(s*1.5,.5,s*.62),M(R.choice(['#54658f','#45557e','#6a7ca8']),0,1,.12))
    b.box((0,6.6,1.2),(44,.2,3.4),M('#5c6c98',0,1,.2))
    for i in range(17):b.ball((-13+i*1.63,6.4,2.5+.25*(i%3)),(1.2,.4,.55),M(['#6a7ca8','#5c6c98','#7f90ba'][i%3],0,1,.15))
    for k in range(2):
        for i in range(-8,9):b.box((i*1.02+(.5 if k%2 else 0),5.2+R.uniform(-.05,.05),.35+k*.66),(1.0,.5,.64),M(R.choice(['#6a7494','#76809f','#5f6988']),0,.9),bev=.06)
    for i in range(-8,8,2):b.box((i*1.02+.5,5.2,1.62),(.95,.52,.62),M('#76809f',0,.9),bev=.07)
    for x in(-6.1,6.1):pillar(b,x,4.5,'#98a2c0',5);b.tor((x,4.5,3.4),.38,.07,GOLD())
    pillar(b,-2.0,4.6,'#98a2c0',2.9);b.ico((-2.0,4.6,3.0),(.38,.36,.3),M('#8a94b0',0,.9));pillar(b,2.3,4.6,'#98a2c0',4.2);b.ico((2.3,4.6,4.3),(.38,.36,.3),M('#8a94b0',0,.9))
    for x in(-4.0,4.3):
        b.cone((x,4.5,0),(x,4.5,3.3),.07,.05,M('#a85a34',.85,.4));b.ball((x,4.5,3.4),.17,M('#fff08a',0,.2,9));scenes.light('POINT',(x,3.6,3.3),80,'#ffe89a',.4)
        for i in range(3):b.tor((x,4.5,1.4+.5*i),.16,.04,GOLD())
    for x0,z0 in((0.2,7.4),):
        p=[V((x0,8.0,z0))]
        for j in range(7):p.append(p[-1]+V(((-1)**j*.42+.1,0,-.75)))
        b.path(p,.06,.02,M('#f4f6ff',0,.2,14));b.path([p[3],p[3]+V((.8,0,-.4)),p[3]+V((1.1,0,-1.1))],.04,.01,M('#f4f6ff',0,.2,12));scenes.light('POINT',(x0,6.8,5),160,'#c8d8ff',1)
    for x in(-7.4,7.2):b.sheet([[(x+d,4.75+.05*math.sin(d*6),z) for d in(-.5,-.15,.2,.5)] for z in(4.2,3.2,2.2,1.5)],M('#3a5fb8',0,.9))
def foundry(b):
    wcol('#b08a70',.36);scenes.room(b,['#54504e','#5e5956','#4a4645'],['#6b4a3e','#765246','#5e4036'],seed=22);scenes.light('AREA',(-4,-5,8),430,'#ffdcb0',4)
    gearw(b,-3.1,4.95,3.0,1.25,14,'#b87a34');gearw(b,-1.15,4.95,1.75,.72,10,'#9a5a38',.2);gearw(b,3.5,4.95,2.6,1.05,12,'#a86a34',.1);gearw(b,5.15,4.95,3.75,.66,10,'#c88a3a',.15)
    for x in(.9,):
        b.box((x,4.6,1.1),(1.7,.8,2.2),M('#3a3436',.2,.8),bev=.1);b.ball((x,4.18,.95),(.5,.1,.55),M('#ff8a2a',0,.3,9));scenes.light('POINT',(x,3.2,1.1),130,'#ff8a3a',.5)
        for i in range(-2,3):b.cone((x+i*.18,4.04,.45),(x+i*.18,4.04,1.5),.03,.03,M('#2a2628',.5,.6))
        b.cone((x,4.7,2.2),(x,4.7,5.2),.3,.26,M('#4a4448',.6,.5));b.tor((x,4.7,3.0),.3,.06,M('#c88a3a',.9,.3))
    for z,c in((4.55,'#a85a34'),(4.15,'#6a6d78')):b.cone((-9,4.75,z),(9,4.75,z),.13,.13,M(c,.8,.4));[b.tor((x,4.75,z),.14,.05,M('#c88a3a',.9,.3),(0,math.pi/2,0)) for x in(-6.12,-2.04,2.04,6.12)]
    for x in(-6.3,6.9):
        b.cone((x,4.4,0),(x,4.4,2.5),.5,.5,M('#8a5a3a',.8,.4),24);b.ball((x,4.4,2.5),(.5,.5,.3),M('#8a5a3a',.8,.4));[b.tor((x,4.4,z),.5,.05,M('#c88a3a',.9,.3)) for z in(.5,1.3,2.1)];b.ball((x,3.92,1.65),(.16,.06,.16),M('#59e0ff',0,.2,5));b.cone((x,4.4,2.7),(x,4.6,4.15),.1,.1,M('#a85a34',.8,.4))
    torch(b,-4.95,4.7,2.0,'#ff8a3a',55);torch(b,2.35,4.7,2.0,'#ff8a3a',55)
N4=dict(spire=spire,foundry=foundry)
