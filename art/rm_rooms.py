import scenes,more
from creatures import *
from scenes import B,R,torch,pillar,wcol,look
import more as _m
scenes=_m.scenes
def grotto(b):
    wcol('#3f90a0',.4);scenes.room(b,['#3f6f78','#4a7f86','#35626c'],['#2a4f5c','#33606c','#234450'],seed=11);scenes.light('AREA',(-4,-5,8),430,'#c8f4ff',4)
    for x,s,c in((-5.9,1.2,'#ff8a7a'),(-2.6,.8,'#f0c84a'),(2.9,1.0,'#e070c0'),(6.1,1.3,'#ff8a7a')):
        for i in range(6):a=i*1.1;b.path([(x,4.3,0),(x+.25*s*math.cos(a),4.2,.6*s),(x+.55*s*math.cos(a),4.1+.2*math.sin(a),(1.1+.25*(i%3))*s)],.12*s,.06*s,M(c,0,.6))
    for x in(-4.3,0,4.4):b.ball((x,4.5,2.6),.22,M('#59e0d0',0,.2,7));scenes.light('POINT',(x,3.6,2.5),70,'#59e0d0',.4)
    for x in(-1.2,1.1):b.sheet([[(x-.5,4.75,9.5),(x+.5,4.75,9.5)],[(x-.42,4.7,5),(x+.4,4.7,5)],[(x-.4,4.6,2.4),(x+.45,4.6,2.4)],[(x-.55,4.5,.3),(x+.55,4.5,.3)],[(x-.7,4.2,-.5),(x+.7,4.2,-.5)]],M('#4f9fb4',0,.12,0,.8))
    for x in(-1.2,1.1):b.ball((x,4.1,0),(1.0,.5,.07),M('#8fd0dc',0,.1));[b.ball((x-.6+.3*i,4.15+.05*(i%2),.08),(.16,.14,.12),M('#d8f0f4',0,.4)) for i in range(5)]
    for i in range(7):b.ball((-6.5+i*2.1,3.4+.3*math.sin(i*2),.08),(.3,.22,.12),M(['#e8d8c0','#d8b0a0'][i%2],0,.5))
def tomb(b):
    wcol('#d0a868',.42);scenes.room(b,['#c09a60','#cca86c','#b48e56'],['#b08a54','#bc965e','#a47f4c'],seed=12);scenes.light('AREA',(-4,-5,8),470,'#ffe8c0',4)
    for x in(-5.6,5.6):
        pillar(b,x,3.7,'#c8a468')
        for z in(1.4,2.2,3.0):b.tor((x,3.7,z),.39,.06,M(['#1f5fa8','#b03a2e','#1f8f7a'][int(z)%3],0,.5))
    for x in(-2.7,2.7):
        b.box((x,4.6,1.1),(1.0,.6,2.2),M('#c8a468',0,.9),bev=.06);h=V((x,4.25,2.6));b.ball(h,(.34,.3,.4),M('#d8b478',0,.8));b.shell(h+V((0,.05,.04)),.42,GOLD(),lambda v:v.z>-.2 and(v.y>-.4 or v.z>.5));[b.box(h+V((s*.4,0,-.35)),(.18,.12,.6),M('#1f4f9a',.2,.5)) for s in(-1,1)];[b.ball(h+V((s*.12,-.28,.05)),.05,M('#59e0d0',0,.2,6)) for s in(-1,1)]
    torch(b,-4.1,4.7,2.6);torch(b,4.1,4.7,2.6);b.ball((0,4.85,3.1),(.75,.08,.75),GOLD());b.ball((0,4.75,3.1),(.3,.06,.3),M('#e0405a',0,.2,1.5))
    for x in(-7,.6,6.8):b.ball((x,2.9,-.05),(1.1,.7,.3),M('#d8b878',0,1))
def manor(b):
    wcol('#6a5a80',.38);scenes.room(b,['#5a3f3a','#644740','#503733'],['#4a3a5a','#524264','#41334f'],seed=13);scenes.light('AREA',(-4,-5,8),400,'#e0d0ff',4)
    for x in(-4.6,0,4.6):
        b.box((x,4.85,3.0),(1.7,.1,2.6),M('#2a1c20',0,.7),bev=.05);b.box((x,4.78,3.0),(1.45,.08,2.35),M('#8fa8e8',0,.3,1.6),bev=.02);b.box((x,4.72,3.0),(.07,.08,2.35),M('#2a1c20'));b.box((x,4.72,3.2),(1.45,.08,.07),M('#2a1c20'));scenes.light('POINT',(x,3.6,2.8),60,'#a8b8ff',.5)
        for s in(-1,1):b.sheet([[(x+s*.75,4.7,4.4),(x+s*1.2,4.6,4.4)],[(x+s*.8,4.65,3.0),(x+s*1.25,4.5,3.0)],[(x+s*.95,4.65,1.6),(x+s*1.3,4.5,1.5)]],M('#8a1f2e',0,.8))
    for x in(-2.3,2.3):
        b.cone((x,4.3,0),(x,4.3,1.5),.07,.05,GOLD())
        for d in(-.3,0,.3):b.cone((x+d,4.3,1.5),(x+d,4.3,1.8),.05,.05,M('#f1e9d0'));b.ball((x+d,4.3,1.95),(.06,.06,.12),M('#b08aff',0,.4,8))
        scenes.light('POINT',(x,3.6,2.0),55,'#b08aff',.3)
    for x in(-6.9,6.9):b.box((x,4.5,1.5),(1.3,.6,3),M('#3a2420',0,.7),bev=.05);[b.box((x-.45+.18*i,4.2,.8+.95*j),(.14,.2,.6),M(['#8a2a2a','#2f6f4a','#2f4f8a','#c89a3a'][(i+j)%4],0,.7),bev=.01) for i in range(6) for j in range(3)]
N3=dict(grotto=grotto,tomb=tomb,manor=manor)
