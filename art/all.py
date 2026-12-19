import sys,os;sys.path.insert(0,'.')
from scenes import *
O='/tmp/r';os.makedirs(O,exist_ok=True);job=sys.argv[1]
reset()
if job=='h':
    setup(288,288,28)
    for c in CLS:
        for s in SPS:
            for p in POSES:clear();stage();hero(c,s,p);render(f'{O}/h_{c}_{s}_{p}.png')
if job=='m':
    setup(288,288,28);sc=bpy.context.scene
    for n in MON:
        sc.render.resolution_x=sc.render.resolution_y=480 if n in BOSS else 288
        for p in('idle','hit'):clear();mstage(n);mon(n,p);render(f'{O}/m_{n}_{p}.png')
    sc.render.resolution_x=sc.render.resolution_y=144
    for n in ITEMS:
        clear();light('AREA',(-3,-4,5),300,'#fff0d8',2.5,(0,0,0));light('AREA',(3,-3,1),120,'#9fc0ff',3,(0,0,0));light('AREA',(0,4,3),300,'#ffffff',2,(0,0,0));cam((0,-6,1.5),(0,0,0),2.0);item(n);render(f'{O}/i_{n}.png')
    sc.render.resolution_x=sc.render.resolution_y=240
    for r,c in RC.items():
        clear();light('AREA',(-3,-4,5),400,'#fff0d8',2.5);light('POINT',(0,-1.2,.4),40,c,.4);cam((0,-7,1.2),(0,0,.55),3.1);b=B();portal(b,(0,0,.1),1.15,c,'#8a849c');render(f'{O}/p_{r}.png')
if job=='s':
    setup(1200,900,48,False)
    for n,f in SCN.items():clear();look();f(B());render(f'{O}/s_{n}.png')
    bpy.context.scene.render.resolution_x=1300;bpy.context.scene.render.resolution_y=1300;bpy.context.scene.cycles.samples=96
    clear();cam((-.6,-12,3.0),(-.5,0,1.95),lens=46);title(B());render(f'{O}/s_title.png')
