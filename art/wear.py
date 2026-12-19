"""Headgear and cloaks. h0-h4: the class's own hat, colored to match armor of that rarity. e1-e4: helmets you equip. c0-c4: cloaks."""
import sys,os;sys.path.insert(0,'/home/claude/art')
from legend import *
CL={'cleric':'#f1ece0','druid':'#4f7a38','wizard':'#2f58b8','warlock':'#3a2a48','sorcerer':'#a3263a','knight':'#27519c','paladin':'#f2ead8','barbarian':'#7a4a2c','rogue':'#2d2f3d','ranger':'#3f6b3a','bard':'#b02c44','monk':'#e0862e','artificer':'#8a5a35','warden':'#5d7a3c'}
LC={'plate':'#a3283a','leather':'#2c2d40','robe':'#26337c'}
def head0(b,cls,P,t):
    k=ARM[cls];h=V((0,-.03,1.56));C=M0(CL[cls] if not t else LC[k] if t==4 else TR[t]['cl'],0,.75)
    S=M0('#b9c2cf',.85,.32) if not t else M0('#efe3c8',.7,.28) if t==4 else M0(TR[t]['st'],.8,.28);Gd=GOLD() if t in(0,4) else M0(TR[t]['tr'],.8,.3)
    if cls=='knight':
        b.shell(h,.43,S,lambda v:v.z>-.5 and(v.y>-.45 or v.z>.42 or abs(v.x)>.72));b.box(h+V((0,-.42,.1)),(.07,.07,.42),S,rot=(.1,0,0));b.tor(h+V((0,0,.18)),.435,.03,Gd)
        b.path([h+V((0,-.2,.47)),h+V((0,0,.62)),h+V((0,.28,.6)),h+V((0,.52,.4)),h+V((0,.62,.1))],.11,.07,M0('#c8372d',0,.9))
    elif cls=='wizard':
        b.tor(h+V((0,.02,.2)),.45,.06,C,(-.08,0,0),sc=(1.15,1.1,.6));b.cone(h+V((0,.02,.16)),h+V((0,.12,.62)),.42,.23,C);b.cone(h+V((0,.12,.6)),h+V((.04,.36,.98)),.235,.1,C);b.cone(h+V((.04,.36,.97)),h+V((.1,.62,1.0)),.1,.02,C);b.tor(h+V((0,.04,.27)),.4,.04,M0('#f0c84a',.5,.4))
    elif cls=='warlock':
        b.tor(h+V((0,0,.2)),.425,.03,S,(.12,0,0));IV=M0('#3a2740',0,.4);q=[h+V((.3,-.08,.28)),h+V((.46,-.1,.5)),h+V((.5,-.02,.74)),h+V((.4,.06,.92))];b.path(q,.095,.012,IV)
        for i in range(3):b.tor(q[0].lerp(q[1],.2+.35*i),.085-.012*i,.014,Gd,dirz=q[1]-q[0])
        b.ico(h+V((0,-.43,.19)),.05,M0('#b56bff',0,.2,4))
    elif cls=='rogue':b.shell(h+V((0,.03,.01)),.46,C,lambda v:v.z>-.75 and(v.y>-.55+.2*abs(v.z) or v.z>.66));b.cone(h+V((0,.3,.28)),h+V((0,.62,.3)),.24,.03,C)
    elif cls=='cleric':b.shell(h,.43,M0('#f7f2e6',0,.8),lambda v:v.z>-.6 and(v.y>-.2 or v.z>.55));b.tor(h+V((0,0,.2)),.42,.035,Gd,(.15,0,0));b.tor(h+V((0,.12,.62)),.26,.025,M0('#ffe28a',0,.3,4))
    elif cls=='bard':b.ball(h+V((.05,.03,.36)),(.48,.46,.13),M0('#8c1f38',0,.8) if not t else C,(-.1,.2,0));b.tor(h+V((.02,.02,.28)),.4,.035,Gd,(-.1,.15,0));b.path([h+V((.35,.1,.4)),h+V((.5,.3,.7)),h+V((.45,.6,.8)),h+V((.35,.8,.65))],.08,.02,M0('#f3f0e0',0,.9))
    elif cls=='artificer':
        b.tor(h+V((0,0,.2)),.425,.045,M0('#4a2d1c'),(.12,0,0))
        for x in(-.15,.15):b.cone(h+V((x,-.38,.24)),h+V((x,-.49,.27)),.12,.11,Gd);b.ball(h+V((x,-.49,.27)),(.085,.03,.085),M0('#7de8ff',0,.1,1))
    elif cls=='druid':
        b.tor(h+V((0,0,.22)),.41,.045,M0('#6b4a2c'),(.1,0,0));A_=M0('#e7d3a8')
        for x in(-1,1):b.path([h+V((x*.25,0,.35)),h+V((x*.42,.04,.62)),h+V((x*.4,.05,.9))],.05,.025,A_);b.limb(h+V((x*.42,.04,.62)),h+V((x*.66,.0,.8)),.035,.015,A_);b.limb(h+V((x*.36,.02,.5)),h+V((x*.2,-.02,.7)),.03,.015,A_)
    elif cls=='paladin':b.tor(h+V((0,0,.2)),.425,.04,Gd,(.12,0,0));b.ball(h+V((0,-.42,.17)),.06,M0('#66d0ff',0,.2,2))
    elif cls=='monk':R_=M0('#b3261e',0,.8);b.tor(h+V((0,0,.2)),.425,.045,R_,(.12,0,0));b.path([h+V((.05,.4,.12)),h+V((.12,.62,.0)),h+V((.1,.78,-.16))],.05,.03,R_)
    elif cls=='sorcerer':b.tor(h+V((0,0,.2)),.425,.03,Gd,(.12,0,0));b.ico(h+V((0,-.43,.2)),.065,M0('#ffb02e',0,.2,3))
    elif cls=='warden':
        for i in range(10):a=i*math.pi/5;b.cone(h+V((.4*math.cos(a),.38*math.sin(a),.22)),h+V((.5*math.cos(a),.48*math.sin(a),.46)),.1,.01,M0(['#6da043','#8bb84f'][i%2],0,.8),seg=5)
        b.tor(h+V((0,0,.2)),.42,.04,M0('#6b4a2c'),(.1,0,0))
def helm(b,kind,t,k=0):
    h=V((0,-.03,1.56));o=lambda x,y,z:h+V((x,y,z));face=lambda v:v.z>-.5 and(v.y>-.45 or v.z>.42 or abs(v.x)>.72);hood=lambda v:v.z>-.75 and(v.y>-.55+.2*abs(v.z) or v.z>.66);S,T_,J,K_,C=mt(t) if 0<t<4 else (None,)*5;Ir=M0('#7d7a78',.7,.5);Br=M0('#7a5a3a',0,.9);B3=M0('#553c26',0,.9)
    if kind=='helm':
        if t==0:b.shell(h,.43,Ir,lambda v:v.z>-.05 or(v.y>.1 and v.z>-.45));b.tor(o(0,0,.02),.45,.04,B3);b.box(o(0,-.45,.0),(.07,.05,.3),Ir);b.path([o(0,-.42,.1),o(0,-.2,.43),o(0,.2,.43),o(0,.44,.1)],.035,.035,B3)
        if t==1:
            b.shell(h,.435,S,face);b.tor(o(0,0,.17),.5,.055,S,(.06,0,0),sc=(1,1,.5));b.tor(o(0,0,.2),.45,.03,T_,(.06,0,0));b.box(o(0,-.45,.04),(.07,.06,.34),T_,rot=(.05,0,0));b.cone(o(0,0,.44),o(0,0,.62),.07,.01,T_,seg=8)
            for i in range(8):a=i*.785;b.ball(o(.49*math.cos(a),.49*math.sin(a),.17),.03,T_)
        if t==2:
            b.shell(h,.435,S,face);b.tor(o(0,0,.18),.45,.035,T_);b.box(o(0,-.43,.1),(.07,.07,.4),T_,rot=(.1,0,0));b.ico(o(0,-.47,.26),.075,J)
            for s in(-1,1):
                b.ball(o(s*.45,.02,.1),(.07,.15,.15),T_)
                for i in range(5):b.cone(o(s*.47,.02+.04*i,.08+.05*i),o(s*(.62-.03*i),.42-.07*i,.36+.14*i),.08,.008,M0('#f2f6ff',.2,.5),seg=8)
            b.path([o(0,-.1,.48),o(0,.2,.62),o(0,.5,.5),o(0,.64,.2)],.09,.05,M0('#2450a0',0,.9))
        if t==3:
            b.shell(h,.44,S,lambda v:v.z>-.72);b.box(o(0,-.46,.02),(.44,.06,.075),M0('#0c0814',0,.5),bev=.01)
            for s in(-1,1):b.box(o(s*.13,-.49,.02),(.15,.03,.045),E_('#e070ff',8),rot=(0,s*.2,0),bev=.005);b.path([o(s*.36,0,.22),o(s*.66,.0,.34),o(s*.78,-.1,.62),o(s*.66,-.2,.88)],.1,.01,K_);b.tor(o(s*.42,0,.25),.1,.03,T_,dirz=(s,0,.5))
            for i in range(5):b.cone(o(0,-.3+.16*i,.4-.02*abs(i-2)*abs(i-2)),o(0,-.2+.18*i,.66-.05*abs(i-2)),.06,0,K_,seg=6)
            for i in(-1,0,1):b.box(o(i*.09,-.43,-.2),(.03,.04,.14),M0('#0c0814'),bev=0)
        if t==4:
            # Wyrmskull: the dragon's own skull, with something still lit inside
            Bn=M0('#e9dcc0',0,.55);B2=M0('#b89f78',0,.7);b.shell(h,.44,Bn,lambda v:v.z>-.35 and(v.y>-.5 or v.z>.3));b.cone(o(0,-.26,.24),o(0,-.84,.16),.3,.15,Bn);b.ball(o(0,-.84,.16),(.16,.12,.11),Bn);b.ball(o(0,-.2,.3),(.36,.3,.2),Bn)
            for s in(-1,1):
                b.ball(o(s*.23,-.4,.32),(.11,.1,.1),M0('#160a08'));b.ball(o(s*.24,-.45,.33),.065,E_('#ff7a1a',9));b.ball(o(s*.06,-.95,.2),.03,M0('#160a08'));b.box(o(s*.22,-.4,.45),(.24,.14,.06),Bn,rot=(.2,s*.35,0),bev=.02)
                b.path([o(s*.26,.1,.36),o(s*.42,.34,.56),o(s*.46,.66,.62),o(s*.4,.92,.8)],.1,.012,B2);b.path([o(s*.4,.08,.14),o(s*.6,.28,.16),o(s*.66,.52,.28)],.07,.01,B2)
                for i in range(4):b.cone(o(s*(.23-.035*i),-.4-.13*i,.1-.005*i),o(s*(.24-.035*i),-.42-.13*i,-.06),.035,0,M0('#fff8e8'),seg=6)
            for i in range(4):b.cone(o(0,-.05+.14*i,.46-.03*i),o(0,.06+.15*i,.64-.05*i),.06,0,B2,seg=6)
    if kind=='hood':
        if t==0:b.shell(o(0,.03,.01),.46,Br,hood);b.cone(o(0,.3,.26),o(0,.6,.16),.24,.04,Br);b.tor(o(0,0,-.34),.33,.06,B3)
        if t==1:
            b.shell(o(0,.03,.01),.46,C,hood);b.cone(o(0,.3,.26),o(0,.66,.12),.24,.03,C);b.tor(o(0,0,.22),.49,.03,T_,(.14,0,0));b.ball(o(.3,-.4,.28),.05,T_)
            for i in range(2):b.path([o(.34,-.34,.28),o(.5+.05*i,-.1+.1*i,.5),o(.56+.08*i,.2+.15*i,.66)],.06,.01,M0(['#c8372d','#e8d8b0'][i],0,.8))
        if t==2:
            b.shell(o(0,.03,.01),.46,C,hood);F_=[M0('#f0f4fa',0,1),M0('#c8d4e4',0,1)]
            for i in range(15):a=-2.35+i*.3357+1.571;b.ball(o(.43*math.cos(a),-.27-.04*math.cos(a)**2,.02+.45*math.sin(a)),(.1,.12,.1),F_[i%2])
            for i in range(10):a=i*.628;b.ball(o(.34*math.cos(a),.02+.3*math.sin(a),-.36),(.12,.12,.09),F_[i%2])
            b.ico(o(0,-.42,.45),.08,J)
            for s in(-1,1):b.cone(o(s*.26,.08,.36),o(s*.36,.12,.66),.13,.02,C,seg=10);b.cone(o(s*.265,.02,.38),o(s*.35,.06,.58),.07,.01,F_[0],seg=8)
        if t==3:
            b.shell(o(0,.03,.01),.46,M0('#241a30',0,.9),hood);b.cone(o(0,.3,.28),o(0,.64,.34),.24,.02,M0('#241a30',0,.9));Bn=M0('#e8dfcc',0,.5);b.shell(h,.4,Bn,lambda v:v.y<-.42 and v.z>-.2)
            for s in(-1,1):b.ball(o(s*.15,-.42,.04),(.095,.05,.085),M0('#0c0814'));b.ball(o(s*.15,-.46,.04),.045,E_('#e070ff',9));b.path([o(s*.22,-.24,.4),o(s*.4,-.14,.62),o(s*.36,-.02,.9)],.05,.02,Bn);b.limb(o(s*.4,-.14,.62),o(s*.62,-.16,.76),.035,.01,Bn)
            b.cone(o(0,-.42,-.02),o(0,-.47,-.09),.04,.01,M0('#0c0814'),seg=4)
        if t==4:
            # Cowl of Ravens: it belongs to the flock, and lends itself out
            K2=M0('#12121c',.1,.45);K3=M0('#252642',.2,.4);b.shell(o(0,.03,.01),.46,K2,hood);b.cone(o(0,-.36,.36),o(0,-.82,.2),.17,.02,M0('#e0a030',.5,.35),seg=10);b.cone(o(0,-.36,.3),o(0,-.7,.17),.12,.02,M0('#a86a18',.4,.4),seg=10)
            for s in(-1,1):
                b.ball(o(s*.27,-.3,.38),.085,E_('#a06aff',8));b.ball(o(s*.29,-.37,.39),.035,M0('#0a0612'))
                for i in range(6):b.cone(o(s*.36,.02+.05*i,.28-.1*i),o(s*(.74-.04*i),.34+.05*i,.5-.2*i),.1,.008,[K2,K3][i%2],seg=5)
            for i in range(7):a=-.9+i*.3;b.cone(o(.3*math.sin(a),.1,.4),o(.5*math.sin(a),.44,.46+.42*math.cos(a)),.09,.006,[K3,K2][i%2],seg=5)
    if kind=='hat':
        if t==0:b.tor(o(0,.02,.2),.46,.055,Br,(-.06,0,0),sc=(1.12,1.1,.5));b.cone(o(0,.02,.17),o(.05,.08,.46),.42,.27,Br);b.ball(o(.05,.08,.45),(.27,.27,.09),Br);b.tor(o(0,.02,.25),.41,.03,B3)
        if t==1:
            b.tor(o(0,.02,.2),.47,.06,C,(-.08,0,0),sc=(1.2,1.15,.5));b.cone(o(0,.02,.16),o(0,.1,.55),.42,.24,C);b.cone(o(0,.1,.54),o(-.06,.36,.8),.24,.04,C);b.tor(o(0,.04,.26),.41,.04,T_);b.box(o(0,-.4,.28),(.14,.05,.12),T_,bev=.02);b.ball(o(.3,-.28,.34),(.12,.04,.07),M0('#6fc23a',0,.6),(0,-.7,.6))
        if t==2:
            b.shell(h,.43,C,lambda v:v.z>-.6 and(v.y>-.2 or v.z>.5));b.tor(o(0,0,.2),.45,.045,T_,(.1,0,0))
            for i in range(9):a=-1.571+(i-4)*.42;u=V((math.cos(a),math.sin(a),0));H_=.5-.07*abs(i-4);b.cone(o(0,0,.22)+u*.44,o(0,0,.22+H_)+u*.5,.07,.0,[M0('#bfe0ff',0,.1,2),S][i%2],seg=5,smooth=False)
            b.ico(o(0,-.48,.24),.085,J)
        if t==3:
            b.tor(o(0,.02,.2),.52,.07,C,(-.1,0,0),sc=(1.25,1.2,.4));b.cone(o(0,.02,.16),o(.02,.08,.6),.43,.25,C);b.cone(o(.02,.08,.58),o(-.12,.2,.98),.255,.12,C);b.cone(o(-.12,.2,.96),o(-.4,.34,1.12),.12,.02,C);b.tor(o(0,.04,.27),.42,.045,K_)
            b.ball(o(0,-.41,.42),(.15,.06,.1),M0('#f4ecff',0,.3,1));b.ball(o(0,-.46,.42),.065,E_('#d070ff',8));b.ball(o(0,-.51,.42),(.02,.02,.05),M0('#0c0814'))
            for i in range(6):a=.3+i*.5;b.box(o(.45*math.cos(a),.04+.45*math.sin(a),.27),(.05,.03,.07),E_('#e070ff',7),rot=(0,0,a+1.57),bev=0)
            b.path([o(-.4,.34,1.12),o(-.44,.3,.98)],.015,.01,T_);b.ico(o(-.45,.3,.92),.07,J)
        if t==4:
            # Crown of Candles: one for every question left unanswered
            Gd=M0('#e8b23a',.9,.22);Wx=M0('#fff4dc',0,.5);b.tor(o(0,0,.21),.44,.045,Gd,(.08,0,0));b.tor(o(0,.02,.52),.36,.04,Gd,(.06,0,0))
            for i in range(4):a=i*1.571+.785;b.cone(o(.43*math.cos(a),.43*math.sin(a),.22),o(.35*math.cos(a),.02+.35*math.sin(a),.52),.022,.022,Gd)
            for i in range(8):
                a=i*.785+.2;r=.37;z=.52;H_=.2+.09*((i*3)%4)/3;p=o(r*math.cos(a),.02+r*math.sin(a),z);b.cone(p,p+V((0,0,H_)),.052,.046,Wx);b.ball(p+V((.04*math.cos(a),.04*math.sin(a),H_*.6)),(.02,.02,.06),Wx);w=.025*math.sin(i*2+k*1.7);b.ball(p+V((0,0,H_+.07)),(.042,.042,.085),E_('#ffb52e',7));b.cone(p+V((0,0,H_+.1)),p+V((w,.03,H_+.23)),.034,0,E_('#ff8a22',6),seg=8)
            b.ico(o(0,-.47,.22),.085,E_('#ff8a22',5))
def cloak(b,cls,P,t,k):
    robe=cls in('cleric','druid','wizard','sorcerer');f=.12+P['lean']*.6;sw=[0,.13,.18,.21,.17,.12,.17,.21,.18,.02,.08,.2,.16,.08,.03,.02,.12,.1,.04,-.04][k];f+=sw;e=.1 if robe else 0
    def cl_(m,w=1,th=.03,z0=.18,up=0):
        R_=((.9,0,1.18),(1.1,.6,.85),(1.35,1.1,.5),(1.55,1.8,z0));b.sheet([[(x*w_*w,.24+up+e*min(1,kk)+f*kk+.04*math.sin(x*9+k*1.3),z) for x in(-.34,-.17,0,.17,.34)] for w_,kk,z in R_],m,th)
    edge=lambda x,kk=1.8,w_=1.55,w=1:V((x*w_*w,.24+e+f*kk+.04*math.sin(x*9+k*1.3),0))
    if t==0:
        c={'paladin':'#b03a2e','knight':'#27519c','ranger':'#33552f','bard':'#5a2266','warden':'#3c5a2c'}.get(cls)
        if c:cl_(M0(c,0,.8))
        return
    cl=lambda c1,r=.05:(b.tor((0,-.02,1.2),.3,r*.6,c1,(.12,0,0),sc=(1.1,.9,1)),)
    if t==5:m=M0('#7a5a3a',0,.95);cl_(m,1.05,z0=.34);b.tor((0,0,1.21),.29,.075,m,sc=(1.1,.95,1));b.ball((0,-.3,1.16),.05,M0('#c9b48a',0,.7));return
    if t==1:
        m=M0('#3a6b45',0,.9);cl_(m,1.12);T_=M0('#b5712e',.8,.3);b.path([edge(x,w=1.12)+V((0,.01,.19)) for x in(-.34,-.17,0,.17,.34)],.025,.025,T_);b.tor((0,0,1.22),.3,.085,m,sc=(1.1,.95,1));b.ball((0,-.31,1.17),.06,T_);b.limb((-.2,-.24,1.18),(.2,-.24,1.18),.018,.018,T_)
    if t==2:
        cl_(M0('#2450a0',0,.75),1.2);T_=M0('#dfe9f7',.8,.28);F_=[M0('#f0f4fa',0,1),M0('#c8d4e4',0,1)];b.path([edge(x,w=1.2)+V((0,.01,.19)) for x in(-.34,-.17,0,.17,.34)],.05,.05,F_[0])
        for i in range(13):a=-.5+i*.345;b.ball((.36*math.cos(a),.02+.3*math.sin(a),1.21),(.115,.11,.1),F_[i%2])
        star(b,V((0,.34+e+f*.95,.72)),.2,T_,4,(0,1,.2),.785);star(b,V((0,.35+e+f*.95,.72)),.26,T_,4,(0,1,.2));b.ico((0,-.32,1.16),.075,E_('#3fa8ff',3))
    if t==3:
        D_=M0('#2a1c44',0,.9);cl_(D_,1.2,z0=.34);G_l=E_('#d070ff',6)
        for i in range(8):x=-.34+i*.097;p=edge(x,1.45,1.48,1.2)+V((0,0,.38));q=edge(x*1.08,1.9,1.55,1.2)+V((0,.03,.05+.13*((i*5)%3)/2));b.cone(p,q,.075,.004,D_,seg=5);b.ball(q,.022,G_l)
        for s in(-1,1):b.sheet([[(s*.06,.28,1.18),(s*.26,.22,1.18),(s*.42,.02,1.16)],[(s*.08,.4,1.5),(s*.34,.32,1.5),(s*.56,.08,1.42)]],D_)
        for i in range(3):b.path([V((-.2+.2*i,.3+e+f*.6,.9)),V((-.26+.24*i,.3+e+f*1.0,.65)),V((-.22+.2*i,.3+e+f*1.5,.42))],.014,.01,G_l)
        b.ico((0,-.3,1.17),.07,G_l)
    if t==4:
        # Phoenix Mantle: it has burned down twice, and grown back both times
        cols=[M0('#ffd35a',.1,.4),M0('#ff9a2a',.1,.45),M0('#f0521a',.05,.5),M0('#b3261e',.05,.55)]
        cl_(M0('#8a1a18',0,.8),1.1,z0=.3)
        for r,(z,kk,w_,n,L_) in enumerate(((.42,1.35,1.5,9,.36),(.66,.85,1.32,8,.32),(.88,.5,1.12,7,.3),(1.08,.15,.95,6,.28))):
            for i in range(n):
                x=(i/(n-1)-.5)*.78;p=V((x*w_,.29+e+f*kk-.12*abs(x)*1.2,z));q=p+V((x*.45,.07+f*.7+.02*math.sin(i*2+k),-L_));b.cone(p,q,.095,.012,cols[r],seg=5)
                if r==0:b.ball(q,(.035,.035,.06),E_('#ffb52e',6))
        for s in(-1,1):
            for i in range(4):b.cone((s*(.2+.06*i),.2-.06*i,1.18),(s*(.36+.13*i),.36-.06*i,1.56-.09*i),.085,.006,cols[3-i],seg=5)
        b.ico((0,-.32,1.16),.085,E_('#ff8a22',6))
KINDH={'plate':'helm','leather':'hood','robe':'hat'}
if __name__=='__main__':
    O=sys.argv[3] if len(sys.argv)>3 else '/tmp/w';os.makedirs(O,exist_ok=True);exr(0,20);tx=f'/tmp/x_w{os.getpid()}.exr';KK=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(20)
    for c in sys.argv[1].split(','):
        for j,w in enumerate(WP[c]):
            for k,P in enumerate(frames(c,w)):
                if k not in KK:continue
                for q,T in(('h',range(5)),('e',range(5)),('c',range(6))):
                    for t in T:
                        o=f'{O}/{q}_{c}_{j}_{t}_{k:02d}'
                        if os.path.exists(o+'_z.png'):continue
                        clear();astage();b=rig(P)
                        if q=='h':head0(b,c,P,t)
                        if q=='e':helm(b,KINDH[ARM[c]],t,k)
                        if q=='c':cloak(b,c,P,t,k)
                        if not any(x.type=='MESH' for x in bpy.data.objects):Image.new('RGBA',(256,256)).save(o+'.png');Image.new('LA',(256,256)).save(o+'_z.png');continue
                        shoot(o,tx,z0of(P))
    print('ALLDONE')
