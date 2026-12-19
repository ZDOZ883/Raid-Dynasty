from kit import *
SK={'human':'#d9a27c','elf':'#f0cdb0','dwarf':'#cf8a66','orc':'#7f9d55','halfling':'#e0ae84','ember':'#c2503f','gnome':'#e8b48c','drake':'#3f8f7a','giant':'#8f9aa8','cat':'#d98a3d'}
HR={'human':'#4a2c1a','elf':'#ecd58f','dwarf':'#b5501f','orc':'#1d1a1c','halfling':'#8a4f22','ember':'#2a1626','gnome':'#f3f0ea','drake':'#2a5f55','giant':'#5a6472','cat':'#f2dcb8'}
SC={'human':1,'elf':1.05,'dwarf':.86,'orc':1.1,'halfling':.78,'ember':1.02,'gnome':.72,'drake':1.08,'giant':1.1,'cat':.98}
STEEL=lambda:M('#b9c2cf',.85,.32);GOLD=lambda:M('#e3aa3c',.85,.3);DARK=lambda:M('#4d5564',.8,.4);WOOD='#7a4a26'
def sword(b,h,d,L=1.0,blade=None,w=.11):
    h=V(h);d=V(d).normalized();b.cone(h-d*.14,h+d*.1,.04,.04,M('#5a2f1b'));b.ball(h-d*.17,.06,GOLD())
    side=d.cross(V((1,0,0)));b.box(h+d*.12,(.34,.08,.06),GOLD(),dirz=d)
    b.box(h+d*(.14+L/2),(w,.035,L),blade or STEEL(),dirz=d,bev=.015);b.cone(h+d*(.14+L),h+d*(.14+L+.14),w*.62,0,blade or STEEL(),seg=4,smooth=False)
SLN=(-1,-.35,0)
def slabq(d):
    """turns the flat of a wide blade toward the side it is seen from"""
    d=V(d).normalized();n=V(SLN);n=n-d*n.dot(d)
    if n.length<.25:n=V((0,0,1))-d*d.z
    n.normalize();x=n.cross(d).normalized();return Matrix((x,n,d)).transposed().to_quaternion().to_euler(),x,n
def slab(b,h,d,L=1.22,t=0,w=.36):
    """a black blade as wide as a door, older than the man who carries it"""
    h=V(h);d=V(d).normalized();e,x,n=slabq(d);BK=M('#1d1a22',.55,.42);ED=STEEL();RN=M('#ff4a3a',0,.3,5) if t<3 else M('#ff7a3a',0,.3,8)
    b.cone(h-d*.26,h+d*.12,.045,.045,M('#5a2f1b'));b.ball(h-d*.29,.07,GOLD())
    for i in range(3):b.tor(h-d*(.2-.07*i),.048,.012,M('#7a4a26'),dirz=d)
    b.box(h+d*.15,(w*1.28,.12,.09),GOLD(),rot=e,bev=.03);b.box(h+d*(.2+L*.46),(w,.07,L*.92),BK,rot=e,bev=.02)
    # the edge, ground bright, with bites taken out of it
    for s in(-1,1):b.box(h+d*(.2+L*.46)+x*s*w*.5,(.05,.045,L*.9),ED,rot=e,bev=.015)
    p=h+d*(.2+L*.92);b.sheet([[p-x*w*.5,p,p+x*w*.5],[p+x*w*(-.18)+d*.12,p+x*w*.04+d*.16,p+x*w*.4+d*.1],[p+x*w*.1+d*.25,p+x*w*.12+d*.26,p+x*w*.14+d*.25]],BK,.07)
    # the red line down the middle, broken in three
    for a,c in((.3,.24),(.6,.2),(.86,.14)):b.box(h+d*(.2+a*L*.92),(.035,.084,c*L),RN,rot=e,bev=0)
def axe(b,h,d):
    h=V(h);d=V(d).normalized();b.cone(h-d*.45,h+d*.95,.045,.045,M(WOOD));n=V((0,-1,0)) if abs(d.y)<.8 else V((0,0,-1));n=(n-d*n.dot(d)).normalized()
    for s in (1,-1):
        c=h+d*.75+n*.2*s
        b.box(c,(.07,.2,.3),STEEL(),dirz=d) if 0 else b.cone(h+d*.75,h+d*.75+n*.36*s,.1,.34,STEEL(),seg=4 if 0 else 20).scale
        o=bpy.context.scene.objects[-1]
        o.matrix_local=Matrix.LocRotScale((h+d*.75+n*.2*s),Matrix((d.cross(n*s),d,n*s)).transposed().to_quaternion(),V((.16,1,1)))
    b.ball(h+d*.97,.07,GOLD())
def hammer(b,h,d):
    h=V(h);d=V(d).normalized();b.cone(h-d*.3,h+d*.75,.045,.045,M(WOOD));b.box(h+d*.78,(.26,.5,.26),STEEL(),dirz=d,bev=.05);b.box(h+d*.78,(.3,.14,.3),GOLD(),dirz=d,bev=.03)
def mace(b,h,d):
    h=V(h);d=V(d).normalized();b.cone(h-d*.2,h+d*.5,.04,.04,DARK());b.ball(h+d*.6,.16,GOLD())
    for i in range(6):
        a=i*math.pi/3;p=V((math.cos(a),math.sin(a),0));q=d.to_track_quat('Z','Y')@p;b.cone(h+d*.6,h+d*.6+q*.25,.07,.01,GOLD(),seg=8)
def staff(b,h,d,orb,kind='orb',lit=3):
    h=V(h);d=V(d).normalized();b.cone(h-d*.75,h+d*.85,.045,.05,M(WOOD if kind!='dark' else '#33252f'))
    t=h+d*1.02;b.ball(t,.15,M(orb,0,.2,lit))
    q=d.to_track_quat('Z','Y')
    for i in range(3):
        a=i*2*math.pi/3;p=q@V((math.cos(a),math.sin(a),0));b.path([h+d*.8,h+d*.9+p*.16,h+d*1.1+p*.19,h+d*1.22+p*.1],.04,.02,GOLD() if kind=='orb' else M('#5f7a34' if kind=='leaf' else '#33252f'))
def bow(b,h,up,fwd,pull):
    h=V(h);up=V(up);fwd=V(fwd);pts=[h+up*(t*.8)+fwd*(.12-.38*abs(t)**1.8) for t in (-1,-.8,-.5,-.2,0,.2,.5,.8,1)]
    b.path(pts,.045,.045,M('#8a4f24'));b.ball(pts[0],.06,GOLD());b.ball(pts[-1],.06,GOLD())
    P=V(pull) if pull else None
    for e in (pts[0],pts[-1]):b.cone(e,P or (pts[0]+pts[-1])/2,.01,.01,M('#fff3d8',0,.5,.4))
    if P:
        dr=(h+fwd*.1-P).normalized();b.cone(P,P+dr*.95,.018,.018,M('#e8d3a0'));b.cone(P+dr*.95,P+dr*1.1,.05,0,STEEL(),seg=8)
def shield(b,c,kind):
    c=V(c)
    if kind=='tower':
        b.box(c,(.62,.08,.82),M('#27519c',.3,.4),bev=.07);b.box(c+V((0,-.03,0)),(.12,.07,.8),GOLD(),bev=.02);b.box(c+V((0,-.03,.08)),(.6,.07,.12),GOLD(),bev=.02);b.ball(c+V((0,-.07,.08)),.1,GOLD())
    else:
        b.ball(c,(.4,.07,.4),M('#f2ead8',.1,.4));b.tor(c,.38,.045,GOLD(),(math.pi/2,0,0));b.ball(c+V((0,-.05,0)),.11,GOLD())
        for a in range(4):
            x=V((math.cos(a*math.pi/2),0,math.sin(a*math.pi/2)));b.cone(c+V((0,-.05,0)),c+x*.32+V((0,-.04,0)),.07,.01,GOLD(),seg=8)
def lute(b,c,d):
    c=V(c);d=V(d).normalized();b.ball(c,(.26,.13,.32),M('#c27a35',0,.3),(0,-.9,0));b.ball(c+V((0,-.11,0)),.08,M('#2a1610'));b.cone(c+d*.2,c+d*.85,.05,.04,M('#5a2f1b'));b.box(c+d*.9,(.14,.06,.14),M('#5a2f1b'),dirz=d)
POSE={'idle':dict(r=(-.56,-.22,.82),l=(.54,-.24,.82),d=(.0,-.35,1),lean=0,hop=0,step=0),
 'wind':dict(r=(-.62,.3,1.5),l=(.5,-.35,.95),d=(-.1,.75,.8),lean=-.16,hop=.0,step=.12),
 'hit':dict(r=(-.3,-.72,1.0),l=(.5,.12,.85),d=(.1,-1,.02),lean=.3,hop=.04,step=.3)}
def hero(cls,sp,pose,yaw=50):
    b=B();P=POSE[pose];skin=M(SK[sp],0,.6);hair=M(HR[sp],0,.7);s=SC[sp];R=V(P['r']);L=V(P['l']);D=V(P['d'])
    robe={'cleric':'#f1ece0','druid':'#4f7a38','wizard':'#2f58b8','sorcerer':'#a3263a'}.get(cls)
    cloth={'knight':'#27519c','paladin':'#f2ead8','barbarian':'#7a4a2c','rogue':'#2d2f3d','ranger':'#3f6b3a','bard':'#b02c44','monk':'#e0862e','artificer':'#8a5a35','warden':'#5d7a3c','warlock':'#3a2a48'}.get(cls,robe);tr={'cleric':'#2aa39a','druid':'#c99a3b','wizard':'#f0c84a','warlock':'#b56bff','sorcerer':'#ffb02e','monk':'#f2ead8'}.get(cls,'#e3aa3c')
    plate=cls in('knight','paladin','warden');C=M(cloth,0,.75);ar=STEEL() if cls=='knight' else GOLD() if cls=='paladin' else M('#9c8a4a',.75,.38) if cls=='warden' else C
    ranged=cls=='ranger';caster=robe is not None
    if caster and cls!='cleric':
        D=V({'idle':(0,-.12,1),'wind':(-.1,.2,1),'hit':(.05,-.55,1)}[pose]);R=V({'idle':(-.6,-.25,.85),'wind':(-.62,-.05,1.2),'hit':(-.4,-.72,1.15)}[pose]);L=V({'idle':(.5,-.35,.85),'wind':(.55,-.3,1.35),'hit':(.4,-.8,1.2)}[pose])
    if ranged:
        L=V({'idle':(.35,-.5,.9),'wind':(.12,-.82,1.15),'hit':(.12,-.82,1.15)}[pose]);R=V({'idle':(-.55,-.1,.75),'wind':(-.3,-.05,1.2),'hit':(-.5,.25,1.25)}[pose])
    if cls=='bard':R=V({'idle':(-.3,-.42,.85),'wind':(-.42,-.4,1.1),'hit':(-.2,-.48,.7)}[pose]);L=V((.62,-.35,1.05))
    if cls=='rogue' and pose=='hit':L=V((.35,-.65,.8))
    if cls=='monk':R=V({'idle':(-.3,-.5,1.0),'wind':(-.5,.1,1.05),'hit':(-.12,-.85,1.12)}[pose]);L=V({'idle':(.32,-.42,1.1),'wind':(.2,-.55,1.15),'hit':(.35,-.1,.95)}[pose])
    if cls=='sorcerer':R=V({'idle':(-.55,-.35,.95),'wind':(-.6,-.1,1.5),'hit':(-.25,-.8,1.15)}[pose]);L=V({'idle':(.55,-.35,.95),'wind':(.6,-.1,1.5),'hit':(.25,-.8,1.2)}[pose])
    if cls=='artificer':L=V({'idle':(.3,-.5,.85),'wind':(.2,-.7,1.05),'hit':(.2,-.62,1.08)}[pose])
    if cls=='warden':D=V({'idle':(0,-.12,1),'wind':(0,-.9,.25),'hit':(.12,-1,.02)}[pose]);R=V({'idle':(-.58,-.2,.95),'wind':(-.62,.25,1.15),'hit':(-.32,-.6,1.05)}[pose])
    if cls in('barbarian',) and pose!='idle':L=R+V((.18,0,-.05))-D.normalized()*.25
    st=P['step']*(.3 if robe else 1);boot=DARK() if plate else M('#1c181a') if cls=='warlock' else M('#4a2d1c')
    # legs
    for x,y in((-.2,-st),(.2,st*.7)) if not robe else((-.16,-.2-st),(.16,-.2)):
        if not robe:b.limb((x,0,.55),(x,y,.14),.15,.12,(DARK() if plate else M({'rogue':'#23242f','ranger':'#6b4a2c','bard':'#e8dcc0','barbarian':SK[sp]}.get(cls,'#4a3a30'))));b.ball((x,y-.07,.1),(.15,.22,.11),boot)
        if plate:b.ball((x,y*.5-.1,.36),.1,ar)
    piv=bpy.data.objects.new('u',None);bpy.context.collection.objects.link(piv);piv.parent=b.root;piv.location=(0,-P['lean']*.4,0);piv.rotation_euler=(P['lean'],0,0);b.up=piv
    if robe:
        b.cone((0,0,.06),(0,0,.95),.46,.27,C,40);b.tor((0,0,.09),.45,.035,M(tr,.3,.5));b.ball((0,0,.93),(.32,.27,.3),C);b.box((0,-.36,.5),(.15,.05,.85),M(tr,.2,.6),rot=(-.21,0,0))
    elif cls=='barbarian':
        b.ball((0,0,.92),(.36,.27,.36),skin);b.box((-.14,-.235,1.0),(.25,.07,.17),skin,rot=(-.15,0,.12),bev=.035);b.box((.14,-.235,1.0),(.25,.07,.17),skin,rot=(-.15,0,-.12),bev=.035);b.cone((0,0,.42),(0,0,.7),.38,.31,M('#8a5a35',0,.9));b.tor((0,0,.7),.32,.055,M('#3d2416'));b.ball((0,-.33,.7),.09,GOLD());b.limb((-.28,-.16,1.12),(.26,-.26,.74),.05,.05,M('#3d2416'))
        for x in(-.38,.38):
            for i in range(7):b.cone((x*.9,0,1.16),(x*1.35+.1*math.cos(i*.9),.14*math.sin(i*.9),1.08+.06*math.sin(i*2)),.12,.01,M('#b99a78',0,.95),seg=8)
    else:
        b.ball((0,0,.9),(.34,.27,.36),ar if plate else C);b.cone((0,0,.42),(0,0,.68),.36,.3,C);b.tor((0,0,.68),.31,.045,M('#3d2416'));b.ball((0,-.31,.68),.07,GOLD())
        if plate:b.box((0,-.25,.95),(.14,.1,.3),GOLD() if cls=='knight' else M('#f2ead8'),rot=(-.1,0,0))
        if cls=='bard':
            for z in(.8,.95,1.08):b.ball((0,-.275+(z-.95)**2,z),.03,GOLD())
    if plate or cls=='rogue':
        for x in(-.4,.4):b.ball((x,0,1.13),(.2,.2,.17),ar if plate else M('#4a3550'))
    if plate:
        for x in(-.42,.42):b.tor((x,0,1.07),.17,.03,GOLD() if cls=='knight' else M('#f2ead8'))
    if cls in('paladin','knight','ranger','bard','warden'):
        f=.12+P['lean']*.6;col={'paladin':'#b03a2e','knight':'#27519c','ranger':'#33552f','bard':'#5a2266','warden':'#3c5a2c'}[cls];b.sheet([[(x*w,.24+f*k+.04*math.sin(x*9),z) for x in(-.34,-.17,0,.17,.34)] for w,k,z in((.9,0,1.18),(1.1,.6,.85),(1.35,1.1,.5),(1.55,1.8,.18))],C if 0 else M(col,0,.8))
    # arms
    sl=skin if cls=='barbarian' else ar if plate else C
    for S,H in((V((-.36,0,1.08)),R),(V((.36,0,1.08)),L)):
        e=(S+H)/2+V((.1*(1 if S.x>0 else -1),.06,-.1));b.limb(S,e,.12,.1,sl);b.limb(e,H,.1 if not caster else .13,.09 if not caster else .15,sl);b.ball(H,.115,skin if not plate else ar)
        if cls=='monk':b.tor(e.lerp(H,.55),.1,.04,M('#f2ead8',0,.9),dirz=H-e);b.ball(H,.125,M('#f2ead8',0,.9))
        if cls=='barbarian':b.tor(e.lerp(H,.6),.1,.035,M('#3d2416'),dirz=H-e)
    # head
    h=V((0,-.03,1.56));r=.4;b.ball(h,(r,r*.95,r*.96),skin)
    for x in(-.15,.15):
        b.ball(h+V((x,-.345,.02)),(.062,.04,.085),M('#16121a',0,.15));b.ball(h+V((x-.018,-.38,.055)),.02,M('#ffffff',0,.3,1))
        b.box(h+V((x,-.365,.145)),(.14,.04,.032),hair,rot=(.1,0,.12*(1 if x>0 else -1)) ,bev=.012)
    b.ball(h+V((0,-.385,-.06)),(.05,.05,.04),skin)
    mz=-.17;b.box(h+V((0,-.352,mz)),(.13,.03,.022),M('#6b2a25'),rot=(-.35,0,0),bev=.01)
    ear=.36
    if sp=='gnome':
        for x in(-1,1):b.cone(h+V((x*.35,.02,-.02)),h+V((x*.6,.06,.1)),.13,.03,skin,seg=12)
        b.ball(h+V((0,-.44,-.07)),(.095,.1,.085),M('#e08a6c',0,.5));b.ball(h+V((0,-.2,-.3)),(.26,.2,.17),hair);b.cone(h+V((0,-.28,-.34)),h+V((0,-.4,-.6)),.17,.03,hair)
    elif sp=='drake':
        b.cone(h+V((0,-.22,-.1)),h+V((0,-.62,-.14)),.25,.15,skin);b.ball(h+V((0,-.62,-.14)),(.16,.12,.13),skin);b.ball(h+V((0,-.4,-.24)),(.17,.25,.07),M('#e8d59a',0,.7))
        for x in(-1,1):
            b.ball(h+V((x*.06,-.72,-.08)),.026,M('#14100c'));b.cone(h+V((x*.36,.0,-.02)),h+V((x*.56,.14,.06)),.09,.0,hair,seg=8);b.path([h+V((x*.2,.0,.28)),h+V((x*.32,.2,.5)),h+V((x*.3,.48,.56))],.08,.015,M('#e6dcc0'))
        b.up=b.root;b.path([(0,.24,.5),(.04,.6,.26),(.12,.92,.2),(.22,1.15,.34)],.15,.03,skin);b.up=piv
    elif sp=='giant':
        for x in(-1,1):b.ball(h+V((x*.39,.02,-.02)),(.06,.07,.1),skin);b.box(h+V((x*.2,-.33,.2)),(.22,.1,.07),skin,rot=(.2,0,x*.15),bev=.03)
        b.box(h+V((0,-.3,-.28)),(.4,.2,.16),skin,bev=.06)
        for x,z,r in((-.22,-.05,.4),(-.27,-.14,.2),(.24,.0,-.5)):b.box(h+V((x,-.35+abs(x)*.25,z)),(.14,.04,.035),M('#4f7fb8',0,.6),rot=(0,r,x),bev=.01)
    elif sp=='cat':
        W=M('#f6e6cc',0,.8);b.ball(h+V((-.085,-.36,-.13)),(.12,.09,.09),W);b.ball(h+V((.085,-.36,-.13)),(.12,.09,.09),W);b.ball(h+V((0,-.45,-.07)),(.05,.035,.035),M('#d9607a',0,.4))
        for x in(-1,1):
            k=.5 if cls in('wizard','bard') else 1;b.cone(h+V((x*.22,.02,.26)),h+V((x*(.33 if k==1 else .52),.04,.66 if k==1 else .4)),.16,.015,skin,seg=10);b.cone(h+V((x*.22,-.05,.3)),h+V((x*(.31 if k==1 else .48),-.03,.58 if k==1 else .38)),.09,.01,M('#f0b8a0',0,.8),seg=10)
            for q in(-.03,.03):b.cone(h+V((x*.15,-.42,-.12+q)),h+V((x*.46,-.42,-.1+q*3)),.009,.004,M('#fff8ea'))
            b.box(h+V((x*.27,-.25,.12)),(.13,.05,.03),M('#8a4a1c',0,.8),rot=(0,x*.4,x*.6),bev=.01)
        b.up=b.root;b.path([(0,.25,.5),(.08,.6,.4),(.2,.8,.7),(.14,.86,1.05)],.085,.06,skin);b.ball((.14,.86,1.08),.075,W);b.up=piv
    elif sp in('elf',):
        for x in(-1,1):b.cone(h+V((x*.35,.02,0)),h+V((x*.74,.12,.2)),.1,.012,skin,seg=12)
    elif sp=='orc':
        for x in(-1,1):b.cone(h+V((x*.35,.02,0)),h+V((x*.6,.1,.08)),.09,.015,skin,seg=12);b.cone(h+V((x*.1,-.35,-.2)),h+V((x*.12,-.43,-.06)),.035,.008,M('#f5ecd2'),seg=10)
    else:
        for x in(-1,1):b.ball(h+V((x*.39,.02,-.02)),(.06,.07,.1),skin)
    if sp=='ember':
        for x in(-1,1):b.path([h+V((x*.2,-.2,.3)),h+V((x*.3,-.16,.48)),h+V((x*.4,0,.56)),h+V((x*.42,.16,.5))],.075,.02,M('#3a2530'))
        b.up=b.root;b.path([(0,.25,.5),(.05,.55,.3),(.15,.8,.35),(.2,.92,.6)],.07,.03,skin);b.cone((.2,.92,.6),(.22,.95,.8),.08,0,skin,seg=8);b.up=piv
    if sp=='dwarf':
        b.ball(h+V((0,-.2,-.3)),(.3,.2,.22),hair);b.cone(h+V((0,-.24,-.38)),h+V((0,-.34,-.8)),.22,.05,hair);
        for x in(-1,1):b.ball(h+V((x*.1,-.38,-.12)),(.12,.06,.05),hair,(0,x*.35,0))
    # hair / headgear
    back=lambda v:v.z>-.45 and (v.y>-.25 or v.z>.52)
    hat=cls in('knight','rogue','wizard','warlock','bard','cleric')
    if cls=='knight':
        b.shell(h,.43,STEEL(),lambda v:v.z>-.5 and(v.y>-.45 or v.z>.42 or abs(v.x)>.72));b.box(h+V((0,-.42,.1)),(.07,.07,.42),STEEL(),rot=(.1,0,0));b.tor(h+V((0,0,.18)),.435,.03,GOLD())
        b.path([h+V((0,-.2,.47)),h+V((0,0,.62)),h+V((0,.28,.6)),h+V((0,.52,.4)),h+V((0,.62,.1))],.11,.07,M('#c8372d',0,.9))
    elif cls=='wizard':
        b.tor(h+V((0,.02,.2)),.45,.06,C,(-.08,0,0),sc=(1.15,1.1,.6));b.cone(h+V((0,.02,.16)),h+V((0,.12,.62)),.42,.23,C);b.cone(h+V((0,.12,.6)),h+V((.04,.36,.98)),.235,.1,C);b.cone(h+V((.04,.36,.97)),h+V((.1,.62,1.0)),.1,.02,C);b.tor(h+V((0,.04,.27)),.4,.04,M(tr,.5,.4));b.shell(h,.42,hair,lambda v:v.z>-.6 and v.y>.0)
    elif cls in('rogue','warlock'):
        b.shell(h+V((0,.03,.01)),.46,C,lambda v:v.z>-.75 and(v.y>-.55+.2*abs(v.z) or v.z>.66));b.cone(h+V((0,.3,.28)),h+V((0,.62,.3)),.24,.03,C)
        if cls=='rogue':b.tor(h+V((0,0,-.33)),.3,.11,M('#b02c44',0,.9),sc=(1,1,.9));b.path([(0.1,.3,1.2),(.16,.55,1.15),(.2,.8+P['lean'],1.02)],.1,.06,M('#b02c44',0,.9))
        else:b.tor(h+V((0,-.02,-.36)),.3,.04,M(tr,0,.5,1.2));
    elif cls=='cleric':
        b.shell(h,.43,M('#f7f2e6',0,.8),lambda v:v.z>-.6 and(v.y>-.2 or v.z>.55));b.tor(h+V((0,0,.2)),.42,.035,GOLD(),(.15,0,0));b.tor(h+V((0,.12,.62)),.26,.025,M('#ffe28a',0,.3,4))
    elif cls=='bard':
        b.shell(h,.42,hair,back);b.ball(h+V((.05,.03,.36)),(.48,.46,.13),M('#8c1f38',0,.8),(-.1,.2,0));b.tor(h+V((.02,.02,.28)),.4,.035,GOLD(),(-.1,.15,0));b.path([h+V((.35,.1,.4)),h+V((.5,.3,.7)),h+V((.45,.6,.8)),h+V((.35,.8,.65))],.08,.02,M('#f3f0e0',0,.9))
    elif cls=='artificer':
        b.shell(h,.42,hair,back) if sp not in('drake','giant','cat') else None
        b.tor(h+V((0,0,.2)),.425,.045,M('#4a2d1c'),(.12,0,0))
        for x in(-.15,.15):b.cone(h+V((x,-.38,.24)),h+V((x,-.49,.27)),.12,.11,GOLD());b.ball(h+V((x,-.49,.27)),(.085,.03,.085),M('#7de8ff',0,.1,1))
    elif sp in('drake','giant','cat') and cls in('monk','sorcerer','warden','ranger','paladin','druid','barbarian'):
        if sp=='drake':
            for i in range(5):b.cone(h+V((0,-.12+.14*i,.4-.05*i*i*.35)),h+V((0,.0+.15*i,.6-.05*i*i*.35)),.08,0,hair,seg=6)
        if sp=='giant' and cls!='barbarian':b.ball(h+V((0,.1,.36)),(.16,.2,.1),hair)
        if sp=='giant' and cls=='barbarian':b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hair)
        if sp=='cat':b.ball(h+V((0,-.16,.36)),(.13,.14,.07),hair)
    else:
        b.shell(h,.425,hair,back)
        if sp in('elf','ember') or cls=='paladin':b.ball(h+V((0,.24,-.28)),(.32,.17,.42),hair)
        if sp in('halfling','human'):
            for i in range(9):a=i*.7;b.ball(h+V((.27*math.cos(a),.06+.25*math.sin(a),.34)),.12,hair)
        if sp=='orc' or cls=='barbarian':b.path([h+V((0,-.2,.42)),h+V((0,.05,.52)),h+V((0,.35,.4)),h+V((0,.5,.05))],.12,.1,hair)
    if cls=='barbarian':
        for x in(-1,1):b.box(h+V((x*.2,-.345,-.07)),(.16,.04,.035),M('#2f6fd0',0,.6),rot=(0,x*.3,x*.5),bev=.01)
        if sp in('human','orc','halfling'):b.ball(h+V((0,-.2,-.27)),(.27,.18,.16),hair)
    if cls=='druid':
        b.tor(h+V((0,0,.22)),.41,.045,M('#6b4a2c'),(.1,0,0))
        for x in(-1,1):
            b.path([h+V((x*.25,0,.35)),h+V((x*.42,.04,.62)),h+V((x*.4,.05,.9))],.05,.025,M('#e7d3a8'));b.limb(h+V((x*.42,.04,.62)),h+V((x*.66,.0,.8)),.035,.015,M('#e7d3a8'));b.limb(h+V((x*.36,.02,.5)),h+V((x*.2,-.02,.7)),.03,.015,M('#e7d3a8'))
    if cls=='paladin':b.tor(h+V((0,0,.2)),.425,.04,GOLD(),(.12,0,0));b.ball(h+V((0,-.42,.17)),.06,M('#66d0ff',0,.2,2))
    if cls=='monk':
        b.tor(h+V((0,0,.2)),.425,.045,M('#b3261e',0,.8),(.12,0,0));b.path([h+V((.05,.4,.12)),h+V((.12,.62,.0)),h+V((.1,.78,-.16))],.05,.03,M('#b3261e',0,.8));b.limb((-.27,-.16,1.12),(.24,-.26,.74),.05,.05,M('#b3261e',0,.8))
        for i in range(9):a=-.2+i*.43;b.ball((.27*math.cos(a-1.57+1.4),.02-.27*math.sin(a),1.2-.05*math.sin(a)),.05,M('#5a2f1b'))
    if cls=='sorcerer':
        b.tor(h+V((0,0,.2)),.425,.03,GOLD(),(.12,0,0));b.ico(h+V((0,-.43,.2)),.065,M('#ffb02e',0,.2,3))
        for x in(-1,1):b.cone((x*.24,.06,1.14),(x*.44,.16,1.5),.15,.02,C,seg=10);b.tor((x*.3,.02,1.1),.15,.025,GOLD())
    if cls=='warden':
        for i in range(10):a=i*math.pi/5;b.cone(h+V((.4*math.cos(a),.38*math.sin(a),.22)),h+V((.5*math.cos(a),.48*math.sin(a),.46)),.1,.01,M(['#6da043','#8bb84f'][i%2],0,.8),seg=5)
        b.tor(h+V((0,0,.2)),.42,.04,M('#6b4a2c'),(.1,0,0))
    if cls=='artificer':
        b.box((0,-.26,.7),(.42,.08,.5),M('#5a3a22',0,.8),rot=(-.08,0,0));b.cone((.0,.3,.7),(0,.34,1.25),.2,.2,GOLD());b.cone((0,.34,1.25),(.0,.36,1.42),.07,.05,DARK());b.ball((0,.36,1.46),.07,M('#7de8ff',0,.2,3))
    if cls=='druid':
        for i in range(12):a=i*math.pi/6;b.cone((.3*math.cos(a),.24*math.sin(a),1.2),(.52*math.cos(a),.44*math.sin(a),.98),.13,.01,M(['#6da043','#8bb84f','#c99a3b'][i%3],0,.8),seg=6)
    # weapons
    lit={'idle':2.2,'wind':5,'hit':9}[pose]
    if cls=='knight':sword(b,R,D);shield(b,L+V((.02,-.16,0)),'tower')
    if cls=='paladin':hammer(b,R,D);shield(b,L+V((.02,-.16,0)),'round')
    if cls=='cleric':
        mace(b,R,D);c=L+V((0,-.08,.1));b.box(c,(.34,.1,.42),M('#2aa39a',0,.5),rot=(-.3,0,0));b.box(c+V((0,-.06,0)),(.06,.04,.26),GOLD(),rot=(-.3,0,0));b.box(c+V((0,-.06,.03)),(.18,.04,.06),GOLD(),rot=(-.3,0,0))
        if pose!='idle':b.ball(L+V((0,-.1,.5)),.13,M('#ffe28a',0,.3,lit))
    if cls=='druid':staff(b,R,D,'#8dff5a','leaf',lit)
    if cls=='wizard':staff(b,R,D,'#59c2ff','orb',lit)
    if cls=='warlock':
        staff(b,R,D,'#8dff5a','dark',lit);c=L+V((.02,-.1,.22));
        for x in(-1,1):b.box(c+V((x*.14,0,.03)),(.28,.06,.34),M('#2a1a35'),rot=(-.6,x*-.35,0));b.box(c+V((x*.13,-.03,.06)),(.24,.05,.3),M('#f0e6c8'),rot=(-.6,x*-.35,0))
        if pose=='hit':b.ico(c+V((0,-.1,.4)),.16,M('#8dff5a',0,.3,lit))
    if cls=='barbarian':axe(b,R,D)
    if cls=='monk' and pose!='idle':b.ball(R+V((0,-.06,0)),.2,M('#9fe8ff',0,.2,lit,.55));b.tor(R+V((0,-.02,0)),.24,.02,M('#9fe8ff',0,.3,lit),(1.4,0,0))
    if cls=='sorcerer':
        for H_,c in((R,'#ffb02e'),(L,'#59c2ff')):
            o=H_+V((0,-.06,.2));b.ico(o,.13 if pose=='idle' else .18,M(c,0,.2,lit))
            for i in range(4 if pose!='idle' else 2):a=i*1.7+H_.x*3;b.path([o,o+V((.14*math.cos(a),-.05,.16*math.sin(a))),o+V((.3*math.cos(a+.4),-.1,.26*math.sin(a+.4)))],.025,.008,M(c,0,.3,lit))
    if cls=='artificer':
        D2=V((0,-.4,1)) if pose!='hit' else V((.1,-1,.3));hammer(b,R,D2);c=L+V((0,-.12,.06));b.box(c,(.16,.5,.2),M('#7a4a26'),bev=.04);b.cone(c+V((0,-.2,.04)),c+V((0,-.52,.04)),.1,.14,GOLD());b.ball(c+V((0,-.52,.04)),.1,M('#7de8ff',0,.2,lit));b.tor(c+V((0,-.1,.1)),.1,.025,DARK())
    if cls=='warden':
        d=D.normalized();b.cone(R-d*.7,R+d*1.0,.04,.04,M(WOOD));b.cone(R+d*1.0,R+d*1.4,.11,0,STEEL(),seg=4,smooth=False);b.tor(R+d*.98,.07,.03,M('#6da043'),dirz=d);c=L+V((.02,-.16,0));b.ball(c,(.42,.08,.46),M('#6b4226',0,.7));b.tor(c,.41,.04,M('#9c8a4a',.75,.38),(math.pi/2,0,0),sc=(1,1.1,1));b.ball(c+V((0,-.07,0)),(.11,.05,.22),M('#8bb84f',0,.6))
        for x in(-1,1):b.ball(c+V((x*.13,-.06,-.06)),(.08,.04,.17),M('#6da043',0,.6),(0,x*.7,0))
    if cls=='rogue':sword(b,R,D,.42,w=.1);sword(b,L,(.1,-1,.15) if pose!='idle' else (0,-.8,.6),.42,w=.1)
    if cls=='ranger':
        bow(b,L,(0,0,1) if pose!='idle' else (0,-.35,1),(0,-1,0) if pose!='idle' else (0,-1,-.35),R if pose=='wind' else None);b.cone((-.12,.3,.75),(-.3,.36,1.35),.12,.14,M('#6b3f22'))
        for i in range(4):
            q=V((-.3+.06*math.cos(i*1.6),.36+.06*math.sin(i*1.6),1.35));b.cone(q,q+V((-.07,.02,.22)),.02,.02,M('#e8d3a0'));b.ball(q+V((-.07,.02,.24)),(.05,.02,.07),M('#c8372d'))
    if cls=='bard':
        lute(b,(-.12,-.38,.85),(1,-.05,.45))
        if pose=='hit':
            for i in range(3):c=V((-.2+.35*i,-.7-.1*i,1.2+.22*i));b.ball(c,(.08,.05,.06),M('#ffd35a',0,.3,4));b.cone(c+V((.07,0,0)),c+V((.07,0,.26)),.015,.015,M('#ffd35a',0,.3,4))
    w=1.14 if sp in('dwarf','orc') else 1.08 if sp in('giant','gnome') else 1
    b.root.scale=(s*w,s*w,s);b.root.rotation_euler=(0,0,math.radians(yaw+(8 if pose=='hit' else 0)));b.root.location=(.12 if pose=='hit' else -.06 if pose=='wind' else 0,0,P['hop'])
    return b
CLS='knight paladin cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer warden'.split();SPS=list(SK);POSES=['idle','wind','hit']
def stage():
    light('AREA',(-3,-4,5),330,'#fff0d8',2.5);light('AREA',(4,-2,2.5),90,'#9fc0ff',3);light('AREA',(1.5,4,4),380,'#ffd9a0',2);cam((0,-8,2.75),(.16,0,1.17),3.6)
