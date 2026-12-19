import re
s=open('mons.py').read();m=open('more.py').read()
s=s[:s.index("def mstage(n):")]
m=m[m.index("# ---- new enemies"):m.index("def prop(b,n):")]
x=s+"\n"+m
x=x.replace("hit=pose=='hit'","hit=pose in('hit','rec')")
x=re.sub(r"\(-\.2\*fat,-\.2 if hit else 0\),\(\.2\*fat,\.15 if hit else 0\)","(-.2*fat,LY(pose,0,-.2)),(.2*fat,LY(pose,1,.15))",x)
x=re.sub(r"\((-?\.\d+),(-?\.\d+) if hit else 0\),\((-?\.\d+),(-?\.\d+) if hit else 0\)",r"(\1,LY(pose,0,\2)),(\3,LY(pose,1,\4))",x)
x=re.sub(r"\((-?\.\d+),(-?\.\d+) if hit else 0\),\((-?\.\d+),(\.12) if hit else 0\)",r"(\1,LY(pose,0,\2)),(\3,LY(pose,1,\4))",x)
x=re.sub(r"piv\(b,(-?\.\d+) if hit else 0\)",r"piv(b,PV(pose,\1))",x)
x=x.replace("(f if hit else 0)","QF(pose,f,x,y)")
x=x.replace("lift=(.55 if hit and i==0 else 0)","lift=(.55 if (hit or pose=='wind') and i==0 else .2 if pose[:4]=='walk' and (pose=='walkA')==((i+(s>0))%2==0) else 0)")
x=re.sub(r"\.15 if pose=='hit' else 0|\.2 if hit else 0\)","FLX",x).replace("FLX","FL(pose)",1) if 0 else re.sub(r"\.15 if pose=='hit' else 0","FL(pose)",x)
x=x.replace(".35,.2 if hit else 0)",".35,FL(pose))")
x=x.replace("pose=='idle'","pose not in('hit','rec')").replace("pose=='hit'","pose in('hit','rec')")
a=x.index("def arms3(pose,a=1):");b=x.index("def eyes(");x=x[:a]+'''def arms3(pose,a=1):
    return {'idle':(V((-.55,-.25,.8)),V((.55,-.25,.8)),V((0,-.4,1))),'walkA':(V((-.55,-.42,.84)),V((.55,-.02,.78)),V((0,-.5,1))),'walkB':(V((-.55,-.02,.78)),V((.55,-.42,.84)),V((0,-.25,1))),'wind':(V((-.62,.32,1.45)),V((.5,-.45,1.0)),V((-.1,.75,.75))),'hit':(V((-.3,-.8,1.0)),V((.3,-.75,.95)),V((.1,-1,-.1))),'rec':(V((-.25,-.62,.68)),V((.42,-.5,.8)),V((.15,-1,-.45)))}[pose]
def LY(p,i,v):return v if p in('hit','rec') else {'walkA':(-.27,.24),'walkB':(.24,-.27),'wind':(.14,-.12)}.get(p,(0,0))[i]
def PV(p,v):return {'hit':v,'rec':v*.6,'wind':-v*.8,'walkA':abs(v)*.25,'walkB':abs(v)*.25}.get(p,0)
def QF(p,f,x,y):
    if p in('hit','rec'):return f
    if p=='wind':return .12 if y<0 else -.1
    if p[:4]=='walk':return .24*(1 if ((x>0)==(y>0))==(p=='walkA') else -1)
    return 0
def FL(p):return {'hit':-.12,'rec':.05,'wind':.42,'walkA':.3,'walkB':-.28}.get(p,0)
'''+x[b:]
open('mons2.py','w').write(x)
