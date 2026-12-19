import sys;sys.path.insert(0,'/home/claude/art')
from legend import *
reset();setup(192,192,32);N='sword greatsword dagger axe hammer mace bow staff lute wraps wand gizmo spear plate leather robe ring amulet'.split();W=Image.new('RGBA',(96*18,96))
pose=frames('knight','sword')[0]
for i,n in enumerate(N):
    clear();light('AREA',(-3,-4,5),300,'#fff0d8',2.5,(0,0,0));light('AREA',(3,-3,1),120,'#9fc0ff',3,(0,0,0));light('AREA',(0,4,3),300,'#ffffff',2,(0,0,0))
    b=B();d=V((1,0,1)).normalized();h=V((-.5,0,-.5));o=2.2;t=(0,0,0)
    if n=='sword':dawnbreaker(b,h,d)
    if n=='greatsword':verdict(b,h,d);t=(.15,0,.15);o=2.5
    if n=='dagger':widow(b,V((-.2,0,-.2)),d);o=1.3
    if n=='axe':splitter(b,h,d);o=2.3;t=(.0,0,0)
    if n=='hammer':oathkeeper(b,h,d);o=2.2
    if n=='mace':mercy(b,h,d);o=1.9
    if n=='bow':starfall(b,(-.1,0,.1),d,(1,0,-1),None);o=2.5
    if n=='staff':stormstaff(b,V((-.1,0,-.1)),d,3,0);o=2.4
    if n=='lute':encore(b,(-.4,0,-.4),d);o=2.0
    if n=='wraps':mountain(b,V((.05,0,.05)),d,1);o=1.1
    if n=='wand':chaos(b,V((-.3,0,-.3)),d,0);o=1.3
    if n=='gizmo':machine(b,V((0,.2,0)),0,5);b.root.rotation_euler=(0,0,math.radians(60));o=1.3
    if n=='spear':root(b,V((-.2,0,-.2)),d);o=2.6
    if n in('plate','leather','robe'):
        c={'plate':'knight','leather':'ranger','robe':'wizard'}[n];b=larmor(c,dict(pose,lean=0,tw=0,roll=0,x=0,hop=0),2);b.root.rotation_euler=(0,0,math.radians(22));m=M0({'plate':'#efe3c8','leather':'#2c2d40','robe':'#26337c'}[n],.5 if n=='plate' else 0,.4)
        if n=='robe':b.cone((0,0,.1),(0,0,.98),.46,.27,m,40)
        else:b.ball((0,0,.9),(.34,.27,.36),m);b.cone((0,0,.42),(0,0,.68),.36,.3,m)
        t=(0,0,.85);o=1.75
    if n=='ring':b.tor((0,0,-.1),.4,.08,M0('#2a3570',.8,.2),(math.pi/2-.35,0,0));star(b,(0,-.12,.4),.3,M0('#ffd860',.3,.25));b.ico((0,-.2,.4),.12,E_('#bfe6ff',6));o=1.5
    if n=='amulet':b.tor((0,.05,.35),.42,.03,GOLD(),(math.pi/2,0,0));b.tor((0,0,-.2),.3,.06,M0('#4a2470',.7,.3),(math.pi/2,0,0));b.ball((0,0,-.2),(.24,.12,.24),E_('#c56bff',6));[b.cone((.3*math.cos(a),0,-.2+.3*math.sin(a)),(.45*math.cos(a),0,-.2+.45*math.sin(a)),.06,0,M0('#8a5ad0',.6,.3),seg=6) for a in(i*.785 for i in range(8))];o=1.7
    cam(V(t)+V((0,-6,1.5)),t,o);render('/tmp/r/leg.png');W.paste(Image.open('/tmp/r/leg.png').convert('RGBA').resize((96,96),Image.LANCZOS),(i*96,0))
W.save('/home/claude/game/img/legs.webp',quality=90);B_=Image.new('RGB',W.size,(50,45,56));B_.paste(W,(0,0),W);B_.save('/tmp/t/li.png')
