import sys,os;sys.path.insert(0,'/home/claude/art')
import anim
from anim import *
import numpy as np,OpenEXR
from PIL import Image
def to8(rgb,a):
    r=np.clip(rgb*2**.35,0,None);al=np.maximum(a,1e-4)[...,None];r=np.clip(r/al,0,1);r=np.where(r<=.0031308,r*12.92,1.055*r**(1/2.4)-.055)
    return np.dstack([r*255+.5,np.clip(a,0,1)*255+.5]).astype(np.uint8)
def exr(n,smp):
    reset();setup(256,256,smp);s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1
    im=s.render.image_settings
    if hasattr(im,'media_type'):im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='32';im.exr_codec='NONE'
    vl=bpy.context.view_layer;vl.use_pass_z=True;vl.use_pass_material_index=True
def shoot(o,t,z0):
    """colour + how near the surface is (128 = level with the hero's spine, brighter = nearer) + material number"""
    render(t);f=OpenEXR.File(t);ch={}
    for p in f.parts:
        for k,c in p.channels.items():ch[k]=c.pixels
    g=lambda *n:next(v for k,v in ch.items() if any(k.endswith(x) for x in n))
    rgba=next((v for k,v in ch.items() if k.endswith('Combined') or k.endswith('Combined.RGBA')),None)
    if rgba is not None and rgba.ndim==3:rgb,a=rgba[...,:3],rgba[...,3]
    else:rgb=np.dstack([g('Combined.R'),g('Combined.G'),g('Combined.B')]);a=g('Combined.A')
    z=g('Depth.Z','Depth.V','Depth');z=z[...,0] if z.ndim==3 else z
    d=np.where(z<50,np.clip(128+(z0-z)*55,1,255),0).astype(np.uint8)
    mk=[v for k,v in ch.items() if 'ndex' in k or 'IndexMA' in k];m=mk[0] if mk else np.zeros_like(z);m=m[...,0] if m.ndim==3 else m
    Image.fromarray(to8(rgb,a)).save(o+'.png');Image.merge('LA',[Image.fromarray(d),Image.fromarray(np.where(m==3,55,np.clip(m,0,2)*120).astype(np.uint8))]).save(o+'_z.png');return ch.keys()
CAMD=(V((0,-8,2.75)),None)
def z0of(P):
    c=bpy.context.scene.camera;bpy.context.view_layer.update();f=c.matrix_world.to_quaternion()@V((0,0,-1));return (V((P['x'],0,P['hop']))-c.matrix_world.translation).dot(f)
src=f
if 'plate=cls in' in src:
    k=src.index("    ranged=cls==");src=src[:k]+"    for m_ in MATS.values():m_.pass_index=0\n    C.pass_index=1\n    if plate:ar.pass_index=2\n"+src[k:]
G=anim.__dict__;exec(src,G)
def body(c,s,P,w):
    old=G['arms'];G['arms']=lambda*a:None
    try:G['act'](c,s,P,w)
    finally:G['arms']=old
if __name__=='__main__':
    O='/tmp/c';os.makedirs(O,exist_ok=True);tag=sys.argv[1].replace(',','');exr(0,20);t=f'/tmp/x_{tag}.exr';lim=int(sys.argv[2]) if len(sys.argv)>2 else 10**9;n=0
    for c in sys.argv[1].split(','):
        for s in SPS:
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(frames(c,w)):
                    o=f'{O}/{c}_{s}_{j}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();body(c,s,P,w);K_=shoot(o,t,z0of(P));n+=1
                    if n>=lim:print(list(K_));sys.exit()
    print('ALLDONE')
