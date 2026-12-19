import bpy, math, random
from mathutils import Vector as V, Matrix
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear(); MESH.clear()
MATS={};MESH={}
def hx(h): 
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c]+[1]
def M(col,metal=0,rough=.55,emit=0,alpha=1):
    k=(col,metal,rough,emit,alpha)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new('m');m.use_nodes=True
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=hx(col);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    if not metal and not emit:
        b.inputs['Coat Weight'].default_value=.12;b.inputs['Coat Roughness'].default_value=.4
    if emit:b.inputs['Emission Color'].default_value=hx(col);b.inputs['Emission Strength'].default_value=.8+emit*.07
    if alpha<1:b.inputs['Alpha'].default_value=alpha
    MATS[k]=m;return m
import bmesh
def base(kind,seg=28):
    k=(kind,seg)
    if k in MESH:return MESH[k]
    bm=bmesh.new()
    if kind=='ball':bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2+2,radius=1)
    if kind=='ico':bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1)
    if kind=='box':bmesh.ops.create_cube(bm,size=1)
    me=bpy.data.meshes.new(kind);bm.to_mesh(me);bm.free()
    if kind=='ball':
        for p in me.polygons:p.use_smooth=True
    MESH[k]=me;return me
class B:
    """one model: parts hang off a root empty"""
    def __init__(s):
        s.root=bpy.data.objects.new('root',None);bpy.context.collection.objects.link(s.root);s.up=s.root
    def add(s,me,mat,mx):
        me=me.copy();me.materials.clear();me.materials.append(mat if not isinstance(mat,str) else M(mat))
        o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.parent=s.up;o.matrix_local=mx;return o
    def ball(s,l,r,mat,rot=(0,0,0)):
        r=(r,)*3 if not isinstance(r,tuple) else r
        from mathutils import Euler
        return s.add(base('ball'),mat,Matrix.LocRotScale(V(l),Euler(rot),V(r)))
    def ico(s,l,r,mat,rot=(0,0,0)):
        r=(r,)*3 if not isinstance(r,tuple) else r
        from mathutils import Euler
        return s.add(base('ico'),mat,Matrix.LocRotScale(V(l),Euler(rot),V(r)))
    def box(s,l,sz,mat,rot=(0,0,0),bev=.03,dirz=None):
        from mathutils import Euler
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=V(sz),verts=bm.verts)
        if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(sz)*.45),segments=2,affect='EDGES',profile=.7)
        me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free()
        q=V(dirz).to_track_quat('Z','Y') if dirz else Euler(rot)
        return s.add(me,mat,Matrix.LocRotScale(V(l),q,V((1,1,1))))
    def cone(s,a,b,r1,r2,mat,seg=24,smooth=True,caps=True):
        a=V(a);b=V(b);d=b-a;bm=bmesh.new()
        bmesh.ops.create_cone(bm,cap_ends=caps,segments=seg,radius1=r1,radius2=max(r2,.0001),depth=d.length)
        me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free()
        if smooth:
            for p in me.polygons:p.use_smooth=len(p.vertices)==4
        return s.add(me,mat,Matrix.LocRotScale((a+b)/2,d.to_track_quat('Z','Y'),V((1,1,1))))
    def limb(s,a,b,r1,r2,mat):
        s.cone(a,b,r1,r2,mat);s.ball(a,r1,mat);s.ball(b,r2,mat)
    def path(s,pts,r1,r2,mat):
        n=len(pts)-1
        for i in range(n):
            s.limb(pts[i],pts[i+1],r1+(r2-r1)*i/n,r1+(r2-r1)*(i+1)/n,mat)
    def tor(s,l,R,r,mat,rot=(0,0,0),dirz=None,sc=(1,1,1)):
        from mathutils import Euler
        bm=bmesh.new();N,n=36,10;vs=[]
        for i in range(N):
            a=2*math.pi*i/N;vs.append([bm.verts.new(((R+r*math.cos(2*math.pi*j/n))*math.cos(a),(R+r*math.cos(2*math.pi*j/n))*math.sin(a),r*math.sin(2*math.pi*j/n))) for j in range(n)])
        for i in range(N):
            for j in range(n):
                f=bm.faces.new((vs[i][j],vs[(i+1)%N][j],vs[(i+1)%N][(j+1)%n],vs[i][(j+1)%n]));f.smooth=True
        me=bpy.data.meshes.new('t');bm.to_mesh(me);bm.free()
        q=V(dirz).to_track_quat('Z','Y') if dirz else Euler(rot)
        return s.add(me,mat,Matrix.LocRotScale(V(l),q,V(sc)))
    def shell(s,l,r,mat,cut,rot=(0,0,0),sc=(1,1,1)):
        """sphere with vertices failing cut(v) removed, thickened: helmets, hoods, hair"""
        from mathutils import Euler
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=26,radius=r)
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not cut(v.co/r)],context='VERTS')
        for f in bm.faces:f.smooth=True
        me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free()
        o=s.add(me,mat,Matrix.LocRotScale(V(l),Euler(rot),V(sc)));md=o.modifiers.new('s','SOLIDIFY');md.thickness=.05;md.offset=1;return o
    def sheet(s,rows,mat,th=.03):
        """cloth/wing from a grid of points"""
        bm=bmesh.new();g=[[bm.verts.new(p) for p in r] for r in rows]
        for i in range(len(g)-1):
            for j in range(len(g[0])-1):
                f=bm.faces.new((g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]));f.smooth=True
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);me=bpy.data.meshes.new('w');bm.to_mesh(me);bm.free()
        o=s.add(me,mat,Matrix());a=o.modifiers.new('u','SUBSURF');a.levels=a.render_levels=2;md=o.modifiers.new('s','SOLIDIFY');md.thickness=th;return o
def light(kind,loc,e,col='#ffffff',size=2,target=(0,0,1)):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=hx(col)[:3]
    if kind=='AREA':l.size=size
    if kind=='POINT':l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,tgt,ortho=None,lens=50):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    c.lens=lens;bpy.context.scene.camera=o;return o
def setup(w,h,samples,transparent=True,world='#8fa0c8',ws=.5):
    s=bpy.context.scene
    import addon_utils;addon_utils.enable('cycles')
    s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=4;s.cycles.use_adaptive_sampling=True
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=transparent
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast' if 0 else 'None';s.view_settings.exposure=.35
    s.view_settings.view_transform='Standard'
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True
    bg=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=hx(world);bg.inputs[1].default_value=ws
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
def render(p):
    bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True)
def clear():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes):
        if m.users==0:bpy.data.meshes.remove(m)
    for D in(bpy.data.lights,bpy.data.cameras,bpy.data.curves):
        for x in list(D):
            if x.users==0:D.remove(x)
    MESH.clear()
