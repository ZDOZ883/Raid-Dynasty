"""The Wrought: people of stone and bronze, lit from inside by a small furnace."""
import sys,os;sys.path.insert(0,'/home/claude/art');AV=sys.argv[1:];sys.argv=['x']
import bare
from bare import *
G=bare.G;G['SK']['wrt']='#a8977a';G['HR']['wrt']='#b98238';G['SC']['wrt']=1.06;hx0=bare.headx
def headx(b,cls,sp,P,h,hair,C,tr,skin):
    hx0(b,cls,'giant',P,h,hair,C,tr,skin) if cls=='barbarian' else None
    if cls!='barbarian':
        o=G['HR']['giant'];k=G['SK']['giant'];hx0(b,cls,'giant',P,h,hair,C,tr,skin)
    br=M0('#b98238',.85,.35);dk=M0('#3a342f',.3,.6);gl=M0('#ffab3a',0,.3,5)
    b.shell(h,.415,dk,lambda v:v.z>.12 and v.y>-.3 or v.y>.05 and v.z>-.3)          # skull plate
    b.box(h+V((0,-.29,.27)),(.34,.12,.1),br,rot=(.35,0,0),bev=.03)                   # brow
    for x in(-1,1):
        b.ball(h+V((x*.15,-.36,.03)),(.085,.05,.062),dk);b.ball(h+V((x*.15,-.392,.03)),(.062,.03,.042),gl)
        b.cone(h+V((x*.36,.02,0)),h+V((x*.47,.02,0)),.12,.1,br,seg=12);b.ball(h+V((x*.47,.02,0)),.05,dk)
        b.box(h+V((x*.25,-.27,-.2)),(.1,.12,.2),br,rot=(0,x*-.2,x*.5),bev=.025)
    b.box(h+V((0,-.3,-.25)),(.36,.17,.15),skin,bev=.045)                            # jaw with a grate
    for i in range(2):b.box(h+V((0,-.392,-.21-.055*i)),(.2-.05*i,.02,.018),gl,bev=.004)
    b.path([h+V((0,-.2,.38)),h+V((0,.1,.45)),h+V((0,.36,.26))],.055,.04,br)
    if cls in('rogue','ranger','monk','bard','barbarian','artificer'):
        z=1.0;b.tor((0,-.285,z),.085,.025,br,(1.5,0,0));b.ball((0,-.285,z),(.07,.03,.07),gl);b.box((0,-.31,z),(.16,.015,.015),dk,bev=0);b.box((0,-.31,z),(.015,.015,.16),dk,bev=0)
s=bare.s
def rp(a,c):
    global s;assert s.count(a)>=1,a;s=s.replace(a,c,1)
rp("skin=M(SK[sp],0,.6)","skin=M(SK[sp],.35,.5) if sp=='wrt' else M(SK[sp],0,.6)")
rp("    if sp=='gnome':\n","    if sp=='wrt':pass\n    elif sp=='gnome':\n")
rp("b.ball(H,(.112,)*3,hm)","b.ball(H,(.118,)*3,hm);(b.tor(e,.105,.035,M('#b98238',.85,.35),dirz=H-S),b.tor(S+(e-S)*.35,.125,.03,M('#b98238',.85,.35),dirz=e-S)) if sp=='wrt' and not robe else None")
rp("        b.box(h+V((x,-.365,.145)),(.14,.04,.032),hair","        if sp!='wrt':b.box(h+V((x,-.365,.145)),(.14,.04,.032),hair")
rp("    b.ball(h+V((0,-.385,-.06)),(.05,.05,.04),skin)","    if sp!='wrt':b.ball(h+V((0,-.385,-.06)),(.05,.05,.04),skin)")
rp("    mz=-.17;b.box(","    mz=-.17\n    if sp!='wrt':b.box(")
G['headx']=headx;exec(s,G)
if __name__=='__main__':
    O=AV[1];K=[int(x) for x in AV[2].split(',')] if len(AV)>2 else range(20);os.makedirs(O,exist_ok=True);exr(0,9);t=f'/tmp/x_r{os.getpid()}.exr'
    for c in AV[0].split(','):
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                o=f'{O}/{c}_wrt_{j}_{k:02d}'
                if k not in K or os.path.exists(o+'_z.png'):continue
                clear();astage();body(c,'wrt',P,w);shoot(o,t,z0of(P))
    print('ALLDONE')
