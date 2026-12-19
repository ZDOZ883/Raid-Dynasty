"""Heroes off duty: relaxed, facing us, a mug in hand. Drawn at the same angle and in the same light as the tavern they stand in."""
import sys,os,math;sys.path.insert(0,'/home/claude/art');Q_=sys.argv[1:];sys.argv=['x']
KIND=Q_[0]           # plain | named | wrt
if KIND=='named':
    import named;from named import *;G=named.G
elif KIND=='wrt':
    import wrought;from wrought import *;G=wrought.G
else:
    import bare;from bare import *;G=bare.G
import body as BD_
RES=360;SPAN=2.75
def tcam(span,x=0,z=1.2):
    o=cam((x,-8,z+1.51),(x,0,z),span);return o
def tlights(k=1):
    light('AREA',(-2.6,-4.2,5.2),300*k,'#ffd7a0',2.4);light('AREA',(3.2,-3.6,2.2),85*k,'#ffb070',2.6);light('AREA',(.3,3.6,2.2),300*k,'#ff9a48',1.8);light('AREA',(0,-5,.6),26*k,'#ffc080',3)
def lerp(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def poses(c):
    P0=dict(frames(c,WP[c][0])[0]);P0.update(lean=0.,roll=0.,tw=-4,step=.02,leg='std',hop=0,x=0,yaw=-26,fx=[],swr=0,swl=0,r=(-.24,-.5,.92),l=(.43,-.34,.66),d=(0,0,1),ld=(0,-.6,.6));P0.pop('pull',None);o=[P0]
    for u in(.3,.65,.92,1):o.append(dict(P0,r=lerp((-.24,-.5,.92),(-.1,-.62,1.33),u),d=lerp((0,0,1),(0,.95,.6),max(0,u*1.4-.4)),lean=-.07*u,tw=-4+4*u))
    for l,t,n in(((.5,-.5,.95),-8,0),((.45,-.62,1.16),-11,.02),((.6,-.52,1.06),-5,-.02)):o.append(dict(P0,l=l,tw=t,roll=n))
    o.append(dict(P0,lean=-.11,roll=.035,tw=2,l=(.4,-.52,.86),r=(-.34,-.52,1.02),blink=1));o.append(dict(P0,blink=1));return o
CUR_P=[None];hx_=G['headx']
def headx(b,cls,sp,P,h,hair,C,tr,skin):
    hx_(b,cls,sp,P,h,hair,C,tr,skin)
    if P.get('blink'):
        for x in(-.15,.15):
            lid=M('#3a342f',.3,.6) if sp=='wrt' else skin;b.ball(h+V((x,-.33,.025)),(.08,.084,.1),lid);b.path([h+V((x-.06,-.395,.0)),h+V((x,-.42,-.022)),h+V((x+.06,-.395,.0))],.011,.011,M('#2a1c18',0,.8))
G['headx']=headx
_k="rot=(.1,0,.12*(1 if x>0 else -1))";assert s.count(_k)==1;s=s.replace(_k,"rot=(.1,.16*(1 if x>0 else -1),0)")
_k="b.box(h+V((0,-.352,mz)),(.13,.03,.022),M('#6b2a25'),rot=(-.35,0,0),bev=.01)";_n="b.path([h+V((-.085,-.365,mz+.025)),h+V((-.045,-.375,mz-.005)),h+V((0,-.378,mz-.014)),h+V((.045,-.375,mz-.005)),h+V((.085,-.365,mz+.025))],.014,.014,M('#5a211d',0,.8))"
assert _k in s;s=s.replace(_k,_n);exec(s,G)
def mug(b,cls,wpn,P,R,L,D):
    d=V(P['d']).normalized();c=R+V((.0,-.12,.02));w=M('#8a5a30',0,.7);w.pass_index=0;b.cone(c-d*.12,c+d*.13,.1,.115,w,seg=18);br=M('#b9a26a',.8,.35);br.pass_index=0
    for t in(-.085,.085):b.tor(c+d*t,.112,.014,br,dirz=d)
    b.ball(c+d*.135,(.1,.1,.035) if abs(d.y)<.3 else (.09,.06,.07),M('#fff3d8',0,.8));b.tor(c+V((-.13,.0,0)),.055,.018,w,rot=(1.57,0,0))
def tbody(c,s,P):
    old=G['arms'];G['arms']=mug
    try:G['act'](c,s,P,WP[c][0] if False else 'fist')
    finally:G['arms']=old
def texr(n):exr(0,n);s=bpy.context.scene;s.render.resolution_x=s.render.resolution_y=RES
if __name__=='__main__':
    from PIL import Image
    O=Q_[1];L=Q_[2].split(',');SS=Q_[3].split(',');K=[int(x) for x in Q_[4].split(',')] if len(Q_)>4 else range(10);os.makedirs(O,exist_ok=True);texr(10);t=f'/tmp/x_t{os.getpid()}.exr'
    for c in L:
        for s_ in SS:
            if KIND=='named' and WHO[s_][0]!=c:continue
            for k,P in enumerate(poses(c)):
                o=f'{O}/{c}_{s_}_{k}'
                if k not in K or os.path.exists(o+'_z.png'):continue
                clear();tlights();tcam(SPAN);tbody(c,s_,P);shoot(o,t,8)
    print('ALLDONE')
