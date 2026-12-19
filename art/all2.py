import sys;sys.path.insert(0,'.')
from scenes import *
reset();setup(288,288,28);sc=bpy.context.scene;OLDS='human elf dwarf orc halfling ember'.split();OLDC=CLS[:10]
sc.render.resolution_x=sc.render.resolution_y=144
for n in('wraps','wand','gizmo','spear'):
    clear();light('AREA',(-3,-4,5),300,'#fff0d8',2.5,(0,0,0));light('AREA',(3,-3,1),120,'#9fc0ff',3,(0,0,0));light('AREA',(0,4,3),300,'#ffffff',2,(0,0,0));cam((0,-6,1.5),(0,0,0),2.0);b=B();D=V((.6,0,.8))
    if n=='wraps':
        for x in(-.32,.32):b.ball((x,0,.1),(.28,.26,.28),M('#f2ead8',0,.9));b.cone((x,0,-.5),(x,0,-.05),.2,.22,M('#b3261e',0,.8));[b.tor((x,0,-.42+.12*k),.215,.025,M('#f2ead8',0,.9)) for k in range(4)]
    if n=='wand':b.cone(D*-.75,D*.45,.06,.045,M('#4a2a5a'));b.ico(D*.6,.2,M('#ffb02e',0,.2,4));b.tor(D*.42,.09,.03,GOLD(),dirz=D)
    if n=='gizmo':b.box((0,0,0),(.95,.3,.34),M('#7a4a26'),rot=(0,-.4,0),bev=.05);b.cone((.35,0,.15),(.8,0,.35),.15,.2,GOLD());b.ball((.82,0,.36),.14,M('#7de8ff',0,.2,4));b.tor((-.1,-.18,0),.16,.045,DARK(),(1.57,0,0))
    if n=='spear':b.cone(D*-1.1,D*.6,.05,.05,M(WOOD));b.cone(D*.6,D*1.1,.15,0,STEEL(),seg=4,smooth=False);b.tor(D*.58,.08,.035,M('#6da043'),dirz=D)
    render(f'/tmp/r/i_{n}.png')
sc.render.resolution_x=sc.render.resolution_y=288
for c in CLS:
    for s in SPS:
        if c in OLDC and s in OLDS:continue
        for p in POSES:
            clear();stage();b=hero(c,s,p)
            if p=='hit':b.root.location.x-=.34
            render(f'/tmp/r/h_{c}_{s}_{p}.png')
print('ALLDONE')
