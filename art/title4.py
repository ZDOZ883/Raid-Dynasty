import sys;q_=sys.argv[1:];sys.argv=['x']
import named;from named import *
import gear as GE
import comp_ as CO
from scenes import portal
R=random.Random(4)
def group(fn,loc,yaw,k=1):
    a=set(bpy.data.objects);fn();E=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(E)
    for o in [o for o in bpy.data.objects if o not in a and o is not E and o.parent is None]:o.parent=E
    E.location=loc;E.rotation_euler=(0,0,math.radians(yaw));E.scale=(k,)*3;return E
def hero(n,kf,wi,loc,yaw,k=1,**kw):
    c=WHO[n][0];w=WP[c][wi];P=dict(frames(c,w)[kf]);P.update(kw)
    def f():named.body(c,n,P,w);GE.weap(c,w,P,0)
    return group(f,loc,yaw-50-P['yaw'],k)
def scene():
    b=B();st=['#3b3f5c','#454a6a','#333750','#4d5376']
    wcol_('#27305c',.5)
    # floor: long slabs leading up to the gate
    b.box((0,6,-.3),(40,44,.3),M('#171a2c',0,1),bev=0)
    for j in range(-11,13):
        x=-9+R.uniform(-.5,.5)
        while x<9:
            w=R.uniform(1.0,1.9);b.box((x+w/2,j*1.02,-.1+R.uniform(-.02,.02)),(w-.05,.97,.2),M(R.choice(st),0,.75),bev=.04);x+=w
    for i in range(5):b.box((0,8.2+i*.75,.12+.22*i),(10.5-i*.6,.9,.26),M(st[i%4],0,.8),bev=.05)
    gy,gz,gr=13.2,6.0,4.1
    b.cone((0,gy+.1,gz),(0,gy,gz),gr,gr,M('#1a63d8',0,.4,3),60)
    for i in range(6):
        r=gr*(.92-.15*i);p=[(r*(1-.03*k)*math.cos(i*.9+k*.32),gy-.08-.02*i,gz+r*(1-.03*k)*math.sin(i*.9+k*.32)) for k in range(13)];b.path([V(x) for x in p],.16-.015*i,.03,M(['#bfe8ff','#7ecbff','#e8f8ff'][i%3],0,.3,9))
    for i in range(22):
        a=i*math.tau/22;u=V((math.cos(a),0,math.sin(a)));c=V((0,gy-.35,gz))+u*(gr+.48);b.box(c,(1.1,1.5,1.28),M(st[i%4],0,.85),rot=(0,-a,0),bev=.09)
        if i%2==0:b.box(c+V((0,-.82,0)),(.42,.1,.42),M('#9fe0ff',0,.2,22),rot=(0,-a+.785,0),bev=.02)
    for s in(-1,1):
        for y,x in((10.4,5.6),(5.2,5.0),(.4,4.5)):
            b.cone((s*x,y,0),(s*x,y,.5),.85,.75,M(st[1],0,.85),8,smooth=False);h=R.uniform(6.5,9) if not(s>0 and y==5.2) else 3.4
            b.cone((s*x,y,.5),(s*x,y,h),.55,.5,M(st[3],0,.85),16)
            for z in(1.0,h-.3):b.tor((s*x,y,z),.58,.1,M(st[2],0,.8))
            if h>4:b.cone((s*(x-.62),y-.5,2.9),(s*(x-.62),y-.5,3.35),.07,.2,IR_());b.ball((s*(x-.62),y-.5,3.62),(.15,.15,.34),M('#ffb040',0,.3,26));b.ball((s*(x-.62),y-.5,3.5),(.2,.2,.2),M('#ff7a20',0,.3,14));light('POINT',(s*(x-1.1),y-1.0,3.5),190 if y<1 else 260,'#ff9a48',.4)
    for i in range(46):
        x=R.uniform(-5,5);y=R.uniform(-3,8);s=R.uniform(.05,.2)
        if abs(x)<2.6 and y<1.5:continue
        b.ico((x,y,s*.4),(s*1.3,s,s*.8),M(R.choice(st),0,.9),(i,i*2,i*3))
    for i in range(26):x=R.uniform(-6,6);z=R.uniform(1,11);y=R.uniform(5,12);b.ico((x,y,z),R.uniform(.03,.1),M(['#9fe0ff','#e8f8ff'][i%2],0,.2,22),(i,i,i))
IR_=lambda:M('#3a3436',.7,.5)
def wcol_(c,e):
    n=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND');n.inputs[0].default_value=kit_hx(c);n.inputs[1].default_value=e
from kit import hx as kit_hx,cam,light
def pet(n,loc,yaw,k):return group(lambda:CO.pose(n,0,0),loc,yaw,k)
if __name__=='__main__':
    q=len(q_)>0;import heroes;heroes.SLN=(-.12,-1,0)
    reset();setup(540 if q else 1080,1080 if q else 2160,20 if q else 72,False);scene()
    st=['#3f4462','#4a5072','#383d58']
    b=B()
    for k,(y,z) in enumerate(((-.9,.62),(-.3,1.24),(.3,1.86))):
        for i in range(6):b.box((-3.75+i*1.5,y+3,z/2-.02),(1.46,6,z),M(st[(i+k)%3],0,.8),bev=.05)
    for x in(-2.75,2.75):b.box((x,-1.15,.3),(.55,.55,.6),M('#565d80',0,.8),bev=.06);b.cone((x,-1.15,.6),(x,-1.15,.95),.2,.34,M('#3a3436',.7,.5));b.ball((x,-1.15,1.08),(.22,.22,.22),M('#ff8a2a',0,.3,10));b.cone((x,-1.15,1.12),(x+.05,-1.15,1.66),.2,.005,M('#ffb040',0,.3,16));b.cone((x-.1,-1.2,1.08),(x-.2,-1.2,1.4),.12,.005,M('#ff9a30',0,.3,14));b.cone((x+.12,-1.2,1.08),(x+.22,-1.2,1.34),.1,.005,M('#ffd070',0,.3,18));light('POINT',(x*.86,-1.9,1.5),70,'#ff9a48',.3)
    import drake;drake.dragon_(b)
    hero('bel',0,0,(-1.84,-2.1,0),18,1.06,l=(.3,-.34,.66));hero('vin',0,0,(1.82,-2.2,0),-14,1.06)
    hero('coy',0,0,(-1.98,.6,1.86),16,1.12,r=(-.52,-.42,.82),d=(-.42,-.3,.86),l=(.5,-.42,.8),ld=(.42,-.3,.86))
    hero('mec',0,0,(1.95,.6,1.86),-14,1.14,r=(-.46,-.3,.72),l=(.56,-.36,.86),bu=(.28,-.1,1),bf=(.25,-1,0))
    hero('wyn',0,1,(.07,-3.5,0),2,1.1,r=(-.68,-.25,.86),d=(-.04,.14,1),l=(.56,-.45,.98))
    light('AREA',(-4,-10,6.5),760,'#ffe0c0',3.4);light('AREA',(5,-8,3.5),260,'#ffb98a',3);light('AREA',(0,9.2,9.5),900,'#58b4ff',3,(0,-1,1));light('POINT',(0,6.5,2.0),260,'#4aa0ff',1.2)
    cam((0,-15.5,2.5),(0,0,3.05),lens=43);sc=bpy.context.scene;sc.view_settings.exposure=.25;sc.render.threads_mode='AUTO';render('/tmp/t/title.png');print('TITLEOK')
