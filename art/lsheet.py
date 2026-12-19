import sys;sys.path.insert(0,'/home/claude/art')
import cmp,os
from cmp import *
C='knight paladin warden cleric druid barbarian rogue ranger wizard warlock bard monk sorcerer artificer'.split()
A=dict(knight='plate',paladin='plate',warden='plate',cleric='robe',wizard='robe',warlock='robe',sorcerer='robe',monk='robe')
op=Image.open
def o2(p,*a):
    if '/tmp/g/' in str(p) and '_4_' in str(p):p=str(p).replace('/tmp/g/','/tmp/l/')
    return op(p,*a)
cmp.Image.open=o2
W=Image.new('RGB',(240*14,240*4),(80,76,90))
for i,c in enumerate(C):
    q=A.get(c,'leather');cmp.TM[4]='#f0e2c4';cmp.TC[4]={'plate':'#a3283a','leather':'#34354a','robe':'#2c3a8c'}[q]
    for n,(j,k) in enumerate(((0,0),(0,6),(1,0),(1,6))):m=cmp.comp(c,'human',j,k,4,4).crop((0,10,240,250));W.paste(m,(i*240,n*240),m)
W.crop((0,0,1680,960)).save('/tmp/t/l1.png');W.crop((1680,0,3360,960)).save('/tmp/t/l2.png')
