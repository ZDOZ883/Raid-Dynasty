"""The shape Vinarius takes: an old bear with a forest on its back."""
import sys;AQ=sys.argv[1:];sys.argv=['x'];exec(open('/home/claude/art/comp.py').read().split("COMP=dict(")[0])
def vbear(b,pose):
    hit=pose in('hit','rec');F=M('#6a4630',0,.95);D=M('#4a2f22',0,.95);W=M('#ece6da',0,.95);K=M('#2a1c18',0,.5);MS=[M(c,0,.9) for c in('#5f8a3a','#7fae4a','#4f7433')];LV=[M(c,0,.8) for c in('#6da043','#c9622a','#e0a83a','#8bb84f')];WD=M('#8a6238',0,.9)
    b.root.scale=(.98,)*3;qf=((-.34,-.38,-.42),(.34,-.38,-.1),(-.34,.52,.2),(.34,.52,.35));quad(b,pose,F,D,(.5,.74,.5),.86,.19,qf)
    b.ball((0,-.28,1.02),(.5,.42,.48),F);b.ball((0,.5,.82),(.46,.44,.46),F)
    for x,y,r in((-.2,-.1,.3),(.16,.1,.34),(-.1,.4,.3),(.22,.52,.26),(0,-.28,.28)):b.ball((x,y,1.3-.12*abs(y-.1)),(r,r,.13),MS[int(r*100)%3])
    for i in range(9):a=i*1.9;x=.26*math.cos(a);y=.12+.42*math.sin(a*1.3);b.cone((x,y,1.36),(x*1.2,y+.02,1.36+.16+.06*(i%3)),.06,.004,MS[i%3],seg=6)
    for x,y,c in((-.26,.05,'#f2b6d8'),(.2,.34,'#ffe08a'),(.05,-.16,'#f2b6d8')):b.ball((x,y,1.46),(.06,.06,.04),M(c,0,.6))
    h=V((0,-.86,1.34)) if not hit else V((0,-1.02,1.1));b.limb((0,-.4,1.05),h+V((0,.12,0)),.4,.34,F);b.ball(h,(.4,.37,.36),F)
    b.ball(h+V((0,-.32,-.1)),(.21,.24,.17),M('#a5805c',0,.95));b.ball(h+V((0,-.54,-.03)),(.085,.06,.06),K);b.ball(h+V((0,-.36,-.24-(.1 if hit else 0))),(.15,.2,.06),M('#a5805c',0,.95))
    if hit:b.ball(h+V((0,-.4,-.22)),(.12,.16,.05),M('#7a2026'));[b.cone(h+V((x,-.5,-.17)),h+V((x,-.52,-.3)),.03,.003,M(BONE),seg=8) for x in(-.08,.08)]
    for s in(-1,1):
        b.ball(h+V((s*.3,.06,.3)),(.12,.07,.12),F);b.ball(h+V((s*.3,.01,.3)),(.07,.04,.07),M('#a5805c'));b.ball(h+V((s*.16,-.31,.1)),(.055,.04,.06),M('#9dff6a',0,.2,5));b.ball(h+V((s*.16,-.35,.1)),(.022,.02,.035),K);b.box(h+V((s*.16,-.32,.2)),(.17,.05,.045),W,rot=(0,-s*.25,0),bev=.02)
        A=[h+V((s*.17,.1,.3)),h+V((s*.34,.16,.62)),h+V((s*.56,.12,.84)),h+V((s*.56,.04,1.14))];b.path(A,.062,.02,WD);b.path([A[1],A[1]+V((s*.02,-.14,.3)),A[1]+V((-s*.04,-.2,.46))],.045,.012,WD);b.path([A[2],A[2]+V((s*.24,-.04,.14)),A[2]+V((s*.34,-.04,.34))],.045,.012,WD)
        for i,(p,o) in enumerate(((A[1],(.1,0,.08)),(A[2],(.1,0,-.06)),(A[3],(.03,0,.05)),(A[2]+V((s*.3,-.04,.28)),(.05,0,.06)),(A[1]+V((-s*.03,-.19,.42)),(0,0,.07)),(A[2]+V((0,0,.1)),(-.1,0,.06)))):b.ball(p+V((s*o[0],o[1],o[2])),(.09,.035,.06),LV[(i+(s>0))%4],(i,s*.6,i*1.3))
    for x,l in((-.13,.32),(0,.46),(.13,.32)):b.cone(h+V((x,-.26,-.22)),h+V((x*.6,-.34,-.24-l)),.11,.012,W,seg=12)
    b.ball((0,1.0,.98),(.12,.12,.12),D)
ALLM['vbear']=vbear
if __name__=='__main__':
    O='/tmp/cm';os.makedirs(O,exist_ok=True);reset();setup(300,300,24);sc=bpy.context.scene;sc.view_settings.exposure=.35;K=[0,2,6] if AQ else range(12)
    from PIL import Image
    for k in K:clear();mstage('vbear');pose('vbear',k);render(f'{O}/vbear_{k:02d}.png')
    if AQ:
        W=Image.new('RGB',(900,300),'#6c6a80')
        for i,k in enumerate(K):m=Image.open(f'{O}/vbear_{k:02d}.png');W.paste(m,(i*300,0),m)
        W.save('/tmp/t/bear.png')
    else:
        W=Image.new('RGBA',(1200,900))
        for k in K:m=Image.open(f'{O}/vbear_{k:02d}.png');W.paste(m,(k%4*300,k//4*300))
        W.save('/home/claude/game/img/f_vbear.webp',quality=84,method=5);print('BEAROK')
