"""Scrolling halls again, now seen from nearly the same height as the characters, with rubble on the floor and scenery in front of the camera."""
import sys,os;sys.path.insert(0,'/home/claude/art');argv=sys.argv[:];sys.argv=['more']
import more
from more import *
from more import proom,plight
import rm_rooms
O=os.environ.get('OH','/tmp/h3');os.makedirs(O,exist_ok=True);TH_=dict(H);TH_.update(rm_rooms.N3)
import rooms4;TH_.update(rooms4.N4)
W=P
# what lies around in each place: (kind, colors, how many)
LIT=dict(warren=('stone',['#6b5340','#7d6248','#4e3b2c']),crypt=('bone',['#d8cfb4','#b8ae94','#5a5f78']),webwood=('leaf',['#5f8a3a','#8a6a2c','#3f5a2a']),frost=('snow',['#eef6ff','#cfe4f8','#a8cdf0']),cinder=('stone',['#3a2a2c','#4a3230','#2a1e22']),
 vault=('coin',['#f0c040','#d89a28','#8a6238']),hollow=('stone',['#3a3458','#4c4470','#2a2444']),grotto=('shell',['#e8d8c0','#4f8f88','#c88a98']),tomb=('sand',['#dcb878','#c8a060','#a8844c']),manor=('leaf',['#6a4a4a','#54405e','#7a5a3a']),spire=('stone',['#8a94b0','#6f7a98','#5a6484']),foundry=('coin',['#c88a3a','#a85a34','#6a6d78']))
def many(fn,x):
    for k in(-1,0,1):
        if abs(x+k*W)<W/2+1.6:fn(x+k*W)
def litter(b,th):
    k,C=LIT[th];R.seed(77)
    for i in range(74):
        x=R.uniform(-W/2,W/2);near=R.random();y=4.75-(near**2.2)*11.5;s=R.uniform(.05,.15)*(1.35 if y>4 else 1);c=M(R.choice(C),.8 if k=='coin' and R.random()<.8 else 0,.3 if k=='coin' else .9);a=R.uniform(0,6.28);t=R.random()
        if k in('stone',) or t<.2 and k!='snow':many(lambda q:b.ico((q,y,.03+s*.3),(s*1.2,s,s*.7),c,(a,a*2,a)),x)
        elif k=='bone':many(lambda q:b.limb((q-s*1.3*math.cos(a),y-s*math.sin(a),.05),(q+s*1.3*math.cos(a),y+s*math.sin(a),.05),s*.28,s*.28,c),x)
        elif k=='leaf':many(lambda q:b.ball((q,y,.03),(s*1.1,s*.6,.015),c,(R.uniform(-.3,.3),.1,a)),x)
        elif k in('snow','sand'):many(lambda q:b.ball((q,y,-.02),(s*6,s*3.4,s*.8),c),x)
        elif k=='coin':many(lambda q:b.cone((q,y,.02),(q+.01,y,.045),s*.6,s*.6,c,seg=14),x)
        elif k=='shell':many(lambda q:b.ball((q,y,.03),(s*1.1,s*.9,s*.4),c,(0,0,a)),x)
    # things settle where the wall meets the floor
    for i in range(34):
        x=-W/2+i*W/34+R.uniform(-.15,.15);s=R.uniform(.12,.34);c=M(R.choice(C) if k!='coin' or R.random()<.3 else '#6a4a30',0,.95);y=4.85-R.uniform(0,.2)
        if k in('snow','sand'):many(lambda q:b.ball((q,y+.1,0),(s*3,s*1.6,s*1.2),c),x)
        else:many(lambda q:b.ico((q,y,s*.25),(s,s*.8,s*.75),c,(x,x*2,x*3)),x)
def front(b,th):
    """dark shapes right in front of the camera"""
    k,C=LIT[th];R.seed(31);D=lambda h:M(h,0,1)
    col=dict(warren='#2a1c14',crypt='#1a1d2c',webwood='#16240f',frost='#4a7fb0',cinder='#1c1014',vault='#33200f',hollow='#151026',grotto='#0e2c34',tomb='#4a3418',manor='#1a1020')[th];m=D(col);hi=D(C[2])
    for i in range(9):
        x=-W/2+i*W/9+R.uniform(-.6,.6);z=R.uniform(.5,1.15)
        if th in('warren','cinder','tomb','crypt','vault'):
            many(lambda q:(b.ico((q,0,0),(z*.8,.4,z*.55),m,(i,i,i)),b.ico((q+.6,0,-.1),(z*.5,.4,z*.4),hi,(i*2,i,i))),x)
            if i%3==0:many(lambda q:b.cone((q-.3,0,-.2),(q-.2,0,1.25),.2,.14,m),x)
        elif th in('webwood','grotto'):
            for j in range(5):
                a=(j-2)*.35+R.uniform(-.1,.1);many(lambda q:b.path([(q,0,-.2),(q+.5*math.sin(a)*z,0,.6*z),(q+1.05*math.sin(a)*z,0,1.1*z*math.cos(a))],.09,.015,m if j%2 else hi),x)
        elif th=='frost':
            for j in range(3):many(lambda q:b.cone((q+j*.25-.2,0,-.2),(q+j*.42-.45,0,z*(1.2-.3*j)),.2,0,M('#9fd0f4',0,.2,0) if j else m,seg=6,smooth=False),x)
        elif th=='hollow':many(lambda q:(b.cone((q,0,-.2),(q+.1,0,z*1.2),.28,.02,m,seg=5,smooth=False),b.ico((q+.5,0,.1),.16,M('#7a3aff',0,.3,1))),x)
        else:
            many(lambda q:b.box((q,0,.1),(.16,.16,1.1),m),x);many(lambda q:b.ball((q,0,.75),.13,hi),x)
    if th=='manor':b.box((0,0,.42),(60,.12,.14),m);b.box((0,0,-.1),(60,.12,.14),m)
if __name__=='__main__':
    L=argv[1].split(',') if len(argv)>1 else list(TH_);reset();setup(1632,1050,36,False);sc=bpy.context.scene;sc.render.threads_mode='FIXED';sc.render.threads=1
    for th in L:
        if not os.path.exists(f'{O}/w_{th}.png'):
            sc.render.film_transparent=False;sc.render.image_settings.color_mode='RGB';sc.render.resolution_x=1632;sc.render.resolution_y=1050;sc.cycles.samples=24;sc.view_settings.exposure=-.05 if th=='frost' else .12
            clear();f=TH_[th];f.__globals__['scenes']=more.scenes;b=B();f(b);litter(b,th);a=math.radians(25);cam((0,5-20*math.cos(a),20*math.sin(a)),(0,5,0),16.32);render(f'{O}/w_{th}.png')
        if th in LIT and th not in('spire','foundry') and not os.path.exists(f'{O}/g_{th}.png'):
            sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA';sc.render.resolution_x=816;sc.render.resolution_y=150;sc.cycles.samples=24
            clear();wcol('#8090b0',.35);b=B();front(b,th);light('AREA',(-3,-5,6),500,'#ffe8d0',5);cam((0,-12,1.0),(0,0,.62),16.32);render(f'{O}/g_{th}.png')
    print('ALLDONE')
