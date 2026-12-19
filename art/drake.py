"""A dragon for the title picture, sculpted as one skin: forms are laid in as balls and then melted together."""
from kit import *
import bmesh
def fuse(b,S,mat,vox=.06,sm=6):
    bm=bmesh.new()
    for l,r in S:
        r=(r,)*3 if not isinstance(r,tuple) else r;bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=16,radius=1,matrix=Matrix.LocRotScale(V(l),None,V(r)))
    me=bpy.data.meshes.new('skin');bm.to_mesh(me);bm.free();o=b.add(me,mat,Matrix.Identity(4))
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=.6;s.iterations=sm;return o
def chain(pts,n):
    """balls along a bent line: each point is (place, radius)"""
    o=[]
    for (a,ra),(c,rc) in zip(pts,pts[1:]):
        ra=V((ra,)*3 if not isinstance(ra,tuple) else ra);rc=V((rc,)*3 if not isinstance(rc,tuple) else rc)
        for i in range(n):t=i/n;o.append((tuple(V(a).lerp(V(c),t)),tuple(ra.lerp(rc,t))))
    o.append((pts[-1][0],pts[-1][1]));return o
def dragon_(b,c=(0,3.3,4.7),k=1.25,ground=1.86,wing=1,mouth=1):
    c=V(c);K=lambda x,y,z:c+V((x,y,z))*k;kk=lambda *r:tuple(q*k for q in r)
    S=M('#a8231c',.05,.5);D=M('#6e1414',.05,.55);Y=M('#e8b26a',0,.6);H=M('#3a2a26',.1,.4);I=M('#f6ead0',0,.35);I2=M('#2a0808',0,.8)
    # skull and muzzle, one skin with the neck
    P=[(K(0,.35,.25),kk(.82,.8,.66)),(K(0,-.1,.12),kk(.7,.6,.5))]
    for s in(-1,1):P+=[(K(s*.44,-.18,.46),kk(.3,.42,.2)),(K(s*.62,.15,-.12),kk(.4,.5,.42)),(K(s*.23,-1.42,.12),kk(.17,.2,.15)),(K(s*.3,-.75,.02),kk(.22,.5,.2))]
    P+=chain([(K(0,-.3,.08),kk(.56,.4,.36)),(K(0,-.95,-.02),kk(.45,.4,.28)),(K(0,-1.4,-.04),kk(.4,.3,.24))],6)
    P+=chain([(K(0,.6,-.05),.78*k),(tuple(c+V((0,1.6,-.9))),1.02),(tuple(c+V((0,2.7,-2.2))),1.3),(tuple(c+V((0,3.9,-3.1))),1.75)],7);fuse(b,P,S,.055*k)
    J=chain([(K(0,.1,-.52),kk(.5,.4,.2)),(K(0,-.6,-.66),kk(.4,.4,.15)),(K(0,-1.2,-.66),kk(.3,.22,.12))],6);fuse(b,J,S,.045*k)
    b.ball(K(0,-.4,-.34),kk(.46,.75,.24),I2);b.ball(K(0,-.55,-.47),kk(.24,.6,.07),M('#c2405a',0,.4))
    if mouth:b.ball(K(0,.05,-.33),kk(.3,.3,.18),M('#ff8a2a',0,.3,16));light('POINT',tuple(K(0,-.9,-.36)),60*k,'#ff7a2a',.2)
    for s in(-1,1):
        for i in range(6):t=i/5;p=K(s*(.49-.16*t),-.5-.82*t,-.16);b.cone(p,p+V((0,0,-(.24 if i in(3,5) else .16)*k)),.055*k,.004,I,seg=12)
        for i in range(5):t=i/4;p=K(s*(.38-.14*t),-.5-.72*t,-.56);b.cone(p,p+V((0,0,.15*k)),.045*k,.004,I,seg=12)
        e=K(s*.47,-.5,.27);b.ball(e,kk(.15,.1,.13),M('#ffc21a',0,.25,7));b.ball(e+V((s*.0,-.085,0))*k,kk(.028,.035,.105),M('#140804',0,.2))
        b.path([K(s*.2,-.72,.33),K(s*.42,-.62,.43),K(s*.7,-.3,.6)],.085*k,.05*k,D)
        b.ball(K(s*.2,-1.6,.14),kk(.055,.04,.04),I2)
        b.path([K(s*.42,.45,.68),K(s*.72,.85,1.1),K(s*.98,.95,1.6),K(s*1.0,.7,2.1),K(s*.86,.4,2.42)],.21*k,.02*k,H)
        for q in range(3):t=.22+.2*q;p=K(s*(.42+.62*t),.45+.5*t,.68+.95*t);b.tor(p,.19*k*(1-.45*t),.03*k,M('#57413a',.1,.5),dirz=V((s*.5,.35,.75)))
        for q,(y,z,l) in enumerate(((.35,.28,.62),(.45,-.02,.72),(.4,-.32,.5))):b.cone(K(s*.72,y,z),K(s*(.72+l),y+.45,z+.16-.1*q),.13*k,.006,H,seg=14)
    for i in range(5):b.cone(K(0,-.05+.22*i,.72-.02*i*i),K(0,.12+.24*i,1.04+.04*i-.02*i*i),.09*k,.005,D,seg=10)
    N=[c+V((0,.62,-.92)),c+V((0,.95,-1.5)),c+V((0,1.35,-2.1)),c+V((0,1.85,-2.7))]
    for i,p in enumerate(N):b.ball(p+V((0,-.05,0)),(.62+.13*i,.3,.36),Y,(-.5,0,0))
    # paws over the edge of the stair
    for s in(-1,1):
        x=s*.62;A=chain([((s*1.9,5.2,2.6),.75),((s*1.25,2.9,2.75),.42),((x,1.35,ground+.28),.3)],7);T=[]
        for q in(-1,0,1):T+=chain([((x+q*.2,1.2,ground+.24),.15),((x+q*.25,.72,ground+.14),.125)],4)
        fuse(b,A+T,S,.05)
        for q in(-1,0,1):b.path([(x+q*.25,.68,ground+.17),(x+q*.265,.45,ground+.14),(x+q*.265,.33,ground-.02)],.07,.008,H)
    if wing:
        W_=M('#b8472a',0,.65);
        for s in(-1,1):
            A=V((s*1.3,6.6,3.6));E=V((s*3.4,7.2,7.6));F=[V((s*6.6,7.6,7.4)),V((s*6.2,7.4,4.6)),V((s*4.6,7.2,2.6)),V((s*2.6,7.0,1.8))];b.path([A,(A+E)/2+V((s*.35,0,.1)),E],.3,.15,S)
            for f in F:b.path([E,E.lerp(f,.5)+V((0,-.15,.25)),f],.12,.025,S)
            b.cone(E,E+V((s*.1,-.1,.7)),.11,.005,H);pr=[F[0],F[1],F[2],F[3],A+V((0,0,-.9))]
            for a,d in zip(pr,pr[1:]):
                n=8;rows=[]
                for i in range(n+1):
                    t=i/n;e=a.lerp(d,t)+(E-(a+d)/2)*(.2*math.sin(math.pi*t));rows.append([E.lerp(e,q)+V((0,-.1*math.sin(math.pi*q),.18*math.sin(math.pi*q)*(1-t))) for q in(0,.25,.5,.75,1)])
                b.sheet(rows,W_,.03)
