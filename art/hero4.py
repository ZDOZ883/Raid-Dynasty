"""What belongs to one hero and nobody else: a weapon of their own, and what they turn into when they let go.
   python3 hero4.py pv | w <who> | form <who>"""
import sys,os;AQ=sys.argv[1:];sys.argv=['x'];sys.path.insert(0,'/home/claude/art')
import named;from named import *
import gear as GE
from gear import mt,ax,rig,skin_,TR
WC=dict(bel='hammer',coy='dagger',vin='staff',mec='bow',phi='sword')
def X(c,m=0.,r=.5,e=0,a=1):
    x=M(c,m,r,e,a)
    if x.pass_index:x=x.copy();x.pass_index=0
    return x
cs,sn=math.cos,math.sin
def tones(t):
    if not t:return X('#b9c2cf',.85,.3),X('#e3aa3c',.85,.28),None
    return mt(t)[0],mt(t)[1],mt(t)[2]
def cog(b,c,r,m,ax_,n=9,w=.05,hub=None):
    q=V(ax_).normalized().to_track_quat('Z','Y');c=V(c);b.tor(c,r*.78,r*.2,m,dirz=ax_)
    for i in range(n):a=i*math.tau/n;u=q@V((cs(a),sn(a),0));e=Matrix((u,V(ax_).normalized().cross(u),V(ax_).normalized())).transposed().to_quaternion().to_euler();b.box(c+u*r,(r*.34,r*.3,w),m,rot=e,bev=.01)
    for i in range(3):a=i*math.tau/3;u=q@V((cs(a),sn(a),0));b.cone(c-u*r*.7,c+u*r*.7,r*.09,r*.09,m,seg=8)
    b.ball(c,r*.24,hub or m)
def bellhammer(b,h,d,t):
    """two chapel bells back to back, rung on whoever deserves it"""
    h=V(h);d=V(d).normalized();S,G_,J=tones(t);x,n=ax(d);WD=X(TR[t]['wd'] if t else '#5a2f1b',0,.6)
    b.cone(h-d*.36,h+d*.62,.05,.05,WD);b.ball(h-d*.4,.075,G_)
    for i in range(3):b.tor(h+d*(.2+.1*i),.056,.014,G_,dirz=d)
    c=h+d*.82;b.ball(c,(.2,.2,.2),S);b.tor(c,.2,.04,G_,dirz=n)
    for s in(-1,1):
        b.cone(c+n*s*.1,c+n*s*.26,.17,.19,G_,seg=28);b.cone(c+n*s*.26,c+n*s*.42,.19,.275,G_,seg=28);b.tor(c+n*s*.42,.272,.03,S,dirz=n);b.ball(c+n*s*.43,.085,J or X('#ffe9a8',0,.3,4));b.tor(c+n*s*.24,.195,.018,S,dirz=n)
    b.cone(c+d*.16,c+d*.36,.07,.008,G_,seg=8)
    if J:
        for s in(-1,1):b.ico(c+x*s*.21,.06,J)
        if t>1:
            for i in range(8):a=i*.785;u=x*cs(a)+d*sn(a);[b.cone(c+n*s*.41+u*.27,c+n*s*.43+u*(.34+.03*t),.04,.004,S,seg=6) for s in(-1,1)]
def die_(b,c,r,e=0):
    c=V(c);W_=X('#fff8ea',0,.4,e);K_=X('#1a141c',0,.5);R=(.5,.4,.6);b.box(c,(r*2,)*3,W_,rot=R,bev=r*.45);q=Euler(R).to_quaternion()
    for u,P_ in((V((0,-1,0)),((0,0),)),(V((0,0,1)),((-.45,-.45),(.45,.45))),(V((-1,0,0)),((-.5,-.5),(0,0),(.5,.5))),(V((1,0,0)),((-.45,-.45),(.45,-.45),(-.45,.45),(.45,.45))),(V((0,1,0)),((-.5,-.5),(.5,.5),(-.5,.5),(.5,-.5),(0,0))),):
        a=V((u.z,u.x,u.y));k=u.cross(a)
        for i,j in P_:b.ball(c+q@(u*r*1.0+a*i*r+k*j*r),r*.2,K_)
from mathutils import Euler
def snakeeyes(b,h,d,t):
    """a curved blade with a loaded die for a pommel"""
    h=V(h);d=V(d).normalized();S,G_,J=tones(t);x,n=ax(d);ED=J or X('#59e0a0',0,.3,2.5);b.cone(h-d*.12,h+d*.1,.04,.04,X('#1f4a4c',0,.7));die_(b,h-d*.2,.075)
    b.path([h+d*.1-n*.15,h+d*.12,h+d*.1+n*.15],.03,.03,G_);rows=[]
    for i in range(9):
        q=i/8;c=h+d*(.12+.56*q)+n*(.02+.2*q*q);w=.085*(1-q**2.2)+.004;rows.append([c-n*w,c+x*.022*(1-q),c+n*w])
    b.sheet(rows,S,.028);b.path([r[2] for r in rows],.016,.006,ED)
    if t>1:[b.cone(rows[k][0],rows[k][0]-n*.1+d*.06,.03,.003,G_,seg=6) for k in(2,4)]
    if t>2:b.ico(h+d*.12,.055,J)
def elder(b,h,d,t,lit):
    """a whole branch, still growing"""
    h=V(h);d=V(d).normalized();S,G_,J=tones(t);x,n=ax(d);W=X(TR[t]['wd'] if t>1 else '#6b4a2c',0,.9);W2_=X('#8a6238',0,.9);LV=[X(c,0,.75) for c in('#6da043','#8bb84f','#c9622a','#e0a83a')]
    P=[h-d*.8,h-d*.4+x*.03,h-x*.01,h+d*.45+x*.04,h+d*.85-x*.02];b.path(P,.05,.058,W);b.path([p+x*.045*sn(i*2)+n*.045*cs(i*2) for i,p in enumerate(P)],.026,.022,W2_)
    c=h+d*1.16;top=h+d*.85
    for s,k in((-1,1),(1,1),(-1,.62),(1,.62)):
        o=n if k<1 else x;b.path([top-x*.02,top+o*s*.24+d*.1,c+o*s*.31+d*.04,c+o*s*.2+d*(.34*k),c+o*s*.08+d*(.5*k)],.05,.01,W)
        for q,(a,l) in enumerate(((.26,.1),(.3,.26),(.2,.42))):p=top+o*s*a+d*l*k*1.1;b.ball(p+o*s*.07,(.075,.035,.05),LV[(q+(k<1)*2+(s>0))%4],(q,s*.6,q*1.4))
    b.ball(c+d*.02,.155,X('#8dff5a',0,.25,max(3,lit)) if not J else mt(t)[2]);b.ball(c+d*.02,.1,X('#e8ffd0',0,.2,9))
    for i in range(3):a=i*2.1;p=h+d*(.62-.2*i)+x*.06*cs(a)+n*.06*sn(a);b.ball(p,(.07,.03,.045),LV[i],(a,.4,a))
    if t>2:[b.ico(top+(x*cs(i*1.57)+n*sn(i*1.57))*.1,.045,J) for i in range(4)]
def minute(b,h,up,fw,pull,t,k=0):
    """a bow with a clock for a heart"""
    h=V(h);up=V(up).normalized();fw=V(fw).normalized();S,G_,J=tones(t);sd=up.cross(fw).normalized();sd=sd if sd.y<0 else -sd;BR=G_;ST=X('#4a5566',.7,.35) if not t else S
    pts=[h+up*(v*.86)+fw*(.16-.42*abs(v)**1.8) for v in(-1,-.75,-.5,-.25,0,.25,.5,.75,1)];b.path(pts[4:],.065,.035,ST);b.path(pts[4::-1],.065,.035,ST)
    for s in(1,-1):
        g=pts[4:] if s>0 else pts[4::-1];cog(b,g[2]+fw*.04,.15,BR,sd,8,.05);b.cone(g[1],g[3]+fw*.1,.02,.014,BR,seg=8)
    c=h+fw*.2;b.tor(c,.15,.03,BR,dirz=sd);b.ico(c,.1,X('#a06bff',0,.2,5));b.tor(c+sd*.02,.1,.012,X('#5ad0ff',0,.3,6),dirz=sd)
    if J:b.ico(c+sd*.08,.045,J)
    P=V(pull) if pull is not None else None;SG=X('#b98cff',0,.3,6)
    for e in(pts[0],pts[-1]):b.cone(e,P if P else(pts[0]+pts[-1])/2,.013,.013,SG)
    if P:dr=(h+fw*.1-P).normalized();b.cone(P,P+dr*1.0,.026,.022,X('#e8d8ff',0,.3,6));b.cone(P+dr*1.0,P+dr*1.24,.085,.003,X('#a06bff',0,.3,8),seg=8);b.tor(P+dr*.92,.09,.014,X('#5ad0ff',0,.3,7),dirz=dr);[b.box(P+dr*.06+q*.04,(.02,.08,.12),X('#2f8f86',0,.7),dirz=dr,bev=0) for q in(up,-up)]
def lesson(b,h,d,t):
    """a short broad arena sword, leaf shaped, worn bright"""
    h=V(h);d=V(d).normalized();S,G_,J=tones(t);BR=X('#c27a3c',.85,.3) if not t else G_;e_,x,n=__import__('heroes').slabq(d)
    b.cone(h-d*.13,h+d*.1,.042,.042,X('#4a2a1c',0,.7));b.tor(h-d*.19,.062,.022,BR,dirz=n);[b.tor(h+d*(-.08+.05*i),.044,.009,BR,dirz=d) for i in range(4)]
    b.path([h+d*.16-x*.22,h+d*.115-x*.1,h+d*.11,h+d*.115+x*.1,h+d*.16+x*.22],.042,.042,BR);b.ball(h+d*.16-x*.22,.052,BR);b.ball(h+d*.16+x*.22,.052,BR)
    for k,m,z in((1,S,.034),(.34,X('#7e8796',.8,.35) if not t else mt(t)[3],.046)):
        rows=[]
        for i in range(13):
            q=i/12;w=(.1+.035*sn(q*3.0-.5))*(1 if q<.72 else max(.02,1-((q-.72)/.28)**1.5))*k;c=h+d*(.13+(1.12 if k==1 else .8)*q);rows.append([c-x*w,c+n*z*(.4 if k==1 else 1)*(1-q*.6),c+x*w])
        b.sheet(rows,m,.03 if k==1 else .05)
    if J:b.ico(h+d*.115-n*.05,.06,J);b.ico(h-d*.19,.04,J)
    if t>1:[b.cone(h+d*.17+x*s*.2,h+d*(.34+.03*t)+x*s*.27,.035,.004,BR,seg=6) for s in(-1,1)]
def tally(b,c,t):
    """a round bronze shield, with a scratch for every fight he won"""
    c=V(c);S,G_,J=tones(t);BR=X('#c27a3c',.85,.3) if not t else G_;F=X('#7a2626',.15,.5) if not t else X(TR[t]['cl'],.15,.5);W_=X('#f6ead0',0,.6,.35) if t<4 else X('#7a2626',0,.6)
    b.ball(c,(.43,.085,.43),F);b.tor(c+V((0,-.01,0)),.415,.05,BR,(math.pi/2,0,0));b.tor(c+V((0,-.075,0)),.155,.02,BR,(math.pi/2,0,0));b.ball(c+V((0,-.08,0)),(.13,.1,.13),BR)
    for i in range(8):a=i*math.pi/4+.39;b.ball(c+V((.415*cs(a),-.055,.415*sn(a))),.03,S)
    for i in range(4):
        a=i*math.pi/2+.785;o=c+V((.265*cs(a),0,.265*sn(a)));y=-.085*math.sqrt(1-(.265/.43)**2)-.012
        for q in range(4):b.cone(o+V((-.069+.046*q,y,-.07)),o+V((-.069+.046*q,y,.07)),.0095,.0095,W_,seg=6)
        b.cone(o+V((-.095,y-.008,-.05)),o+V((.095,y-.008,.05)),.0095,.0095,W_,seg=6)
    if J:b.ico(c+V((0,-.18,0)),.06+.01*t,J)
    if t>1:
        for i in range(8 if t<4 else 12):a=i*math.tau/(8 if t<4 else 12);b.cone(c+V((.43*cs(a),0,.43*sn(a))),c+V(((.53+.02*t)*cs(a),-.02,(.53+.02*t)*sn(a))),.055,.003,[S,G_][i%2],seg=6)
def sigweap(who,P,t,k=0):
    cls=WHO[who][0];w=WC[who];b=rig(P);skin_(t);A=GE.G;R=V(P['r']);L=V(P['l']);D=V(P['d']).normalized();LD=V(P.get('ld') or D).normalized();no=lambda*a,**q:None;old={n:A[n] for n in('hammer','sword','staff','bow')+(('shield',) if who=='phi' else ())};A.update({n:no for n in old})
    try:A['arms'](b,cls,w,P,R,L,V(P['d']))
    finally:A.update(old);skin_(0)
    if who=='bel':
        if not P.get('hide'):bellhammer(b,R,D,t)
        if t:GE.shieldx(b,L+V((.02,-.16,0)),t,False)
    if who=='phi':
        if not P.get('hide'):lesson(b,R,D,t)
        tally(b,L+V((.02,-.17,0)),t)
    if who=='coy':snakeeyes(b,R,D,t);snakeeyes(b,L,LD,t)
    if who=='vin':elder(b,R,D,t,P['lit'])
    if who=='mec':
        minute(b,L,P.get('bu') or(0,0,1),P.get('bf') or(0,-1,0),R if P.get('pull') else None,t,k)
        if t:b.tor((-.28,.35,1.28),.14,.03,mt(t)[1],dirz=(-.18,.06,.6))
    return b
# ---------- what they become ----------
def form(who,P,u,k=0):
    """drawn on top of the body, for as long as the ability lasts"""
    b=rig(P);s_=SC[who];b.root.scale=(s_,)*3;h=V((0,-.04,1.72))
    if who=='bel':
        W=[X('#fff3c8',0,.4,2.6),X('#ffd86a',0,.4,2.2),X('#ffb93a',0,.4,1.8)]
        for s in(-1,1):
            o=V((s*.2,.3,1.12));f=.1*math.sin(k*.8)
            for lay,(n,l,w,m) in enumerate(((7,1.42,.15,W[2]),(6,1.08,.15,W[1]),(5,.72,.14,W[0]))):
                for i in range(n):
                    a=1.28-i*(1.8/(n-1))+f;dr=V((s*cs(a),.16,sn(a)+.12)).normalized();L_=l*u*(1-.055*i);sd=dr.cross(V((0,1,0))).normalized();o2=o+V((0,-.045*lay+.01*i,0));rows=[]
                    for q in range(8):
                        t=q/7;wd=w*u*(.28+1.0*t-1.16*t**3.2);c=o2+dr*L_*t+V((0,0,.1*u*math.sin(t*2.6)));rows.append([c-sd*wd,c+V((0,-.03,0)),c+sd*wd])
                    b.sheet(rows,m,.02)
            b.ball(o,(.13*u,.1*u,.15*u),W[0])
        b.tor(h+V((0,.1,.78)),.3*u,.028,X('#ffe9a0',0,.3,7),rot=(.25,0,0))
    if who=='coy':
        G1=X('#59f0a8',0,.3,5);S=X('#cfe0ee',.8,.25)
        for i in range(6):
            a=i*math.tau/6+k*.35;c=V((cs(a)*1.02*u,sn(a)*.95*u,1.0+.28*sn(a*2+k*.3)));t=V((-sn(a),cs(a),.15)).normalized();b.cone(c,c+t*.46,.085,.004,S,seg=4,smooth=False);b.cone(c-t*.2,c,.035,.035,X('#1f4a4c',0,.6));b.tor(c,.07,.024,G1,dirz=t);b.ball(c-t*.22,.045,G1)
        die_(b,h+V((0,.05,.95+.05*math.sin(k))),.15*u,2.2);b.tor(h+V((0,.05,.95)),.27*u,.018,G1,rot=(.3,.2,0))
    if who=='mec':
        V1=X('#a06bff',0,.3,6);V2=X('#5ad0ff',0,.3,7);V3=X('#f0e0ff',0,.3,9);c=V((0,.5,1.3));ez=V((0,0,1));ex=V((1,0,0))
        for r,w,m in((.98,.03,V1),(.86,.016,V2),(.5,.02,V1)):b.tor(c,r*u,w,m,dirz=(0,1,0))
        for i in range(8):
            a=i*math.tau/8+k*.12;d_=ex*sn(a)+ez*cs(a);b.cone(c+d_*.58*u,c+d_*.82*u,.045,.006,V2,seg=4,smooth=False)
            if i%2==0:b.ico(c+d_*.98*u,.07,V3)
        for i in range(3):a=i*math.tau/3+k*.15;[b.cone(c+(ex*cs(a+o)+ez*sn(a+o))*.5*u,c+(ex*cs(a+o+2.094)+ez*sn(a+o+2.094))*.5*u,.013,.013,V1,seg=6) for o in(0,1.047)]
        for i,(x,z) in enumerate(((-.62,1.75),(.66,1.85),(-.86,1.25),(.9,1.3))):
            o=V((x*u,.1+.05*sn(k+i),z+.05*sn(k*.8+i*2)));d_=V((0,-1,.06));cl_=[V1,V2,X('#ff6ad8',0,.3,6),X('#9dff6a',0,.3,6)][i];b.cone(o+V((0,.3,0)),o+d_*.28,.018,.018,V3,seg=8);b.cone(o+d_*.28,o+d_*.52,.07,.003,cl_,seg=6);b.box(o+V((0,.28,0)),(.015,.14,.12),cl_,bev=0)
    if who=='phi':
        A1=X('#ffc24a',0,.3,5);A2=X('#ffd98a',0,.3,4);LF_=X('#ffe08a',0,.35,2.2)
        for i in range(3):
            a=i*math.tau/3+k*.42-.6;c=V((cs(a)*1.12*u,sn(a)*1.0*u,1.3+.12*sn(k*.6+i*2)));o=V((cs(a),sn(a),0)).normalized();sd=V((-o.y,o.x,0))
            b.tor(c,.27*u,.032,A1,dirz=o);b.ball(c+o*.02,(.075,)*3,A1);[b.ball(c+o*.02+(sd*cs(q*1.571+.785)+V((0,0,sn(q*1.571+.785))))*.17*u,(.026,)*3,A2) for q in range(4)]
            b.cone(c-o*.015,c+o*.015,.255*u,.255*u,X('#8a3a14',0,.4,.7),seg=28)
        for s in(-1,1):
            for i in range(6):
                a=.25+i*.46;n_=V((s*sn(a),cs(a),0));t=V((s*cs(a),-sn(a),0));p=h+V((n_.x*.385*u,.02+n_.y*.375*u,.235-.03*i));q=(t*.8+n_*.35+V((0,0,.55))).normalized()
                b.cone(p,p+q*.1,.02,.052,LF_,seg=8);b.cone(p+q*.1,p+q*.22,.052,.003,LF_,seg=8);q=(t*.9+n_*.4-V((0,0,.2))).normalized();b.cone(p,p+q*.08,.015,.04,A1,seg=8);b.cone(p+q*.08,p+q*.17,.04,.003,A1,seg=8)
    if who=='wyn':
        Rd=X('#ff4a3a',0,.3,7);K_=X('#1c1524',0,.5);b.path([h+V((.3,-.02,.3)),h+V((.5,.04,.62)),h+V((.46,-.02,1.0))],.085,.008,K_);b.ball(h+V((.15,-.4,.02)),(.07,.03,.085),Rd)
        for i in range(5):a=i*1.3+k*.5;b.ico((.7*cs(a),.6*sn(a),.3+.4*i),.05,Rd)
    return b
def nframes(who,cls,w):
    """the class's poses, with the bells carried clear of his own face"""
    F=frames(cls,w)
    if who=='bel' and w=='hammer':
        for k in [*range(0,9),19]:F[k]['d']=(-.55,.1,.83) if k!=19 else (-.6,.35,.7);F[k]['r']=(F[k]['r'][0]-.06,F[k]['r'][1],F[k]['r'][2]-.02)
    if who=='phi' and w=='sword':
        for k in [*range(0,9),19]:F[k]['d']=(-.8,-.1,.6) if k!=19 else (-.75,.3,.55);x,y,z=F[k]['r'];F[k]['r']=(x-.07,y,z-.03)
    if who=='phi':
        for k in range(15,19):F[k]['fx']=[tuple('#ffc24a' if v=='#8fc0ff' else v for v in q) for q in F[k]['fx']]
    return F
def whole(who,P,j,t=0,f=0,k=0,w=True):
    cls,_=WHO[who];P=dict(P)
    if who=='wyn' and f:P['wing']=max(P.get('wing',0),f)
    named.body(cls,who,P,WP[cls][j])
    if f:form(who,P,f,k)
    if w:
        if who in WC and j==0:sigweap(who,P,t,k)
        else:GE.weap(cls,WP[cls][j],P,t)
if __name__=='__main__':
    if AQ[0]=='pv':
        from PIL import Image
        reset();setup(420,420,16);WW=AQ[1].split(',') if len(AQ)>1 else['bel','coy','vin','mec','phi'];C=[tuple(int(v) for v in q.split('.')) for q in AQ[2].split(',')] if len(AQ)>2 else [(0,0,0),(0,0,11),(0,1,12),(0,3,13),(0,2,3),(1,0,0),(1,0,3),(1,4,13)];W=Image.new('RGB',(8*340,len(WW)*340),'#6c6a80')
        for y,n in enumerate(WW):
            for x,(f,t,k) in enumerate(C):
                clear();astage();P=nframes(n,WHO[n][0],WP[WHO[n][0]][0])[k];whole(n,P,0,t,f,k);render('/tmp/t/h4.png');m=Image.open('/tmp/t/h4.png').resize((380,380),Image.LANCZOS);W.paste(m,(x*340-20,y*340-30),m)
        W.save('/tmp/t/h4pv.png')
    if AQ[0]=='w':
        O='/tmp/hw';os.makedirs(O,exist_ok=True);exr(0,7);tx=f'/tmp/x_hw{os.getpid()}.exr'
        for n in AQ[1].split(','):
            c=WHO[n][0]
            for k,P in enumerate(nframes(n,c,WC[n])):
                for t in range(5):
                    o=f'{O}/{n}_{t}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();sigweap(n,P,t,k);shoot(o,tx,z0of(P))
        print('ALLDONE')
    if AQ[0]=='body':
        O='/tmp/d6';exr(0,16);tx=f'/tmp/x_hb{os.getpid()}.exr'
        for n in AQ[1].split(','):
            c=WHO[n][0]
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(nframes(n,c,w)):clear();astage();named.body(c,n,P,w);shoot(f'{O}/{c}_{n}_{j}_{k:02d}',tx,z0of(P))
        print('ALLDONE')
    if AQ[0]=='form':
        O='/tmp/hf';os.makedirs(O,exist_ok=True);exr(0,14);tx=f'/tmp/x_hf{os.getpid()}.exr'
        for n in AQ[1].split(','):
            c=WHO[n][0]
            for j,w in enumerate(WP[c]):
                for k,P in enumerate(nframes(n,c,w)):
                    o=f'{O}/{c}_{n}_{j}_{k:02d}'
                    if os.path.exists(o+'_z.png'):continue
                    clear();astage();whole(n,P,j,0,{15:.45,16:.85}.get(k,1),k,False);shoot(o,tx,z0of(P))
        print('ALLDONE')
