"""Bodies with nothing on their heads or backs. Hats and capes become their own layers."""
import sys,os;sys.path.insert(0,'/home/claude/art')
import body as BD
from body import *
M0=M
def headx(b,cls,sp,P,h,hair,C,tr,skin):
    hh=M0(HR[sp],0,.71);hh.pass_index=3;back=lambda v:v.z>-.45 and(v.y>-.25 or v.z>.52);fur=sp in('drake','giant','cat')
    if fur:
        if sp=='drake':[b.cone(h+V((0,-.12+.14*i,.4-.05*i*i*.35)),h+V((0,.0+.15*i,.6-.05*i*i*.35)),.08,0,hh,seg=6) for i in range(5)]
        if sp=='giant' and cls!='barbarian':b.ball(h+V((0,.1,.36)),(.16,.2,.1),hh)
        if sp=='giant' and cls=='barbarian':b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hh)
        if sp=='cat':b.ball(h+V((0,-.16,.36)),(.13,.14,.07),hh)
    else:
        b.shell(h,.405 if cls in('knight','rogue','wizard','warlock','cleric','bard') else .425,hh,back)
        if cls not in('knight','rogue','warlock','wizard','cleric'):
            if sp in('elf','ember') or cls=='paladin':b.ball(h+V((0,.24,-.28)),(.32,.17,.42),hair)
        if sp in('halfling','human'):
            for i in range(9):a=i*.7;b.ball(h+V((.27*math.cos(a),.06+.25*math.sin(a),.34 if cls not in('knight','rogue','warlock') else .3)),.12,hh)
        if (sp=='orc' or cls=='barbarian') and cls not in('knight','rogue','warlock','cleric','wizard'):b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hh)
    if cls=='barbarian':
        for x in(-1,1):b.box(h+V((x*.2,-.345,-.07)),(.16,.04,.035),M('#2f6fd0',0,.6),rot=(0,x*.3,x*.5),bev=.01)
        if sp in('human','orc','halfling'):b.ball(h+V((0,-.2,-.27)),(.27,.18,.16),hair)
    if cls=='rogue':b.tor(h+V((0,0,-.33)),.3,.11,M('#b02c44',0,.9),sc=(1,1,.9));b.path([(0.1,.3,1.2),(.16,.55,1.15),(.2,.8+P['lean'],1.02)],.1,.06,M('#b02c44',0,.9))
    if cls=='warlock':b.tor(h+V((0,-.02,-.36)),.3,.04,M(tr,0,.5,1.2))
    if cls=='monk':
        b.limb((-.27,-.16,1.12),(.24,-.26,.74),.05,.05,M('#b3261e',0,.8))
        for i in range(9):a=-.2+i*.43;b.ball((.27*math.cos(a-1.57+1.4),.02-.27*math.sin(a),1.2-.05*math.sin(a)),.05,M('#5a2f1b'))
    if cls=='sorcerer':
        for x in(-1,1):b.cone((x*.24,.06,1.14),(x*.44,.16,1.5),.15,.02,C,seg=10);b.tor((x*.3,.02,1.1),.15,.025,GOLD())
    if cls=='artificer':b.box((0,-.26,.7),(.42,.08,.5),M('#5a3a22',0,.8),rot=(-.08,0,0));b.cone((.0,.3,.7),(0,.34,1.25),.2,.2,GOLD());b.cone((0,.34,1.25),(.0,.36,1.42),.07,.05,DARK());b.ball((0,.36,1.46),.07,M('#7de8ff',0,.2,3))
    if cls=='druid':
        for i in range(12):a=i*math.pi/6;b.cone((.3*math.cos(a),.24*math.sin(a),1.2),(.52*math.cos(a),.44*math.sin(a),.98),.13,.01,M(['#6da043','#8bb84f','#c99a3b'][i%3],0,.8),seg=6)
s=BD.src;i=s.index("    # hair / headgear");j=s.index("    arms(b,cls,wpn,P,R,L,D)");s=s[:i]+"    headx(b,cls,sp,P,h,hair,C,tr,skin)\n"+s[j:]
i=s.index("    if cls in('paladin','knight','ranger','bard','warden'):\n");j=s.index("    # arms",i);s=s[:i]+s[j:]
G['headx']=headx;exec(s,G)
_o=BD.Image.fromarray
if __name__=='__main__':
    # material numbers: 1 cloth, 2 metal, 3 hair that a helmet hides
    import numpy as np
    real=np.clip
    O=os.environ.get('OD','/tmp/d');os.makedirs(O,exist_ok=True);tag=sys.argv[1].replace(',','');exr(0,9);t=f'/tmp/x_d{os.getpid()}.exr';KK=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(20);SS=sys.argv[3].split(',') if len(sys.argv)>3 else SPS
    for c in sys.argv[1].split(','):
        for s_ in SS:
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(frames(c,w)):
                    if k not in KK:continue
                    o=f'{O}/{c}_{s_}_{j}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();body(c,s_,P,w);shoot(o,t,z0of(P))
    print('ALLDONE')
