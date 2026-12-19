import sys;sys.path.insert(0,'.')
from anim import *
from PIL import Image
reset();setup(192,192,32);light('AREA',(-3,-4,5),300,'#fff0d8',2.5,(0,0,0));light('AREA',(3,-3,1),120,'#9fc0ff',3,(0,0,0));light('AREA',(0,4,3),300,'#ffffff',2,(0,0,0));cam((0,-6,1.5),(0,0,0),2.0)
sword(B(),V((-.62,0,-.62)),V((1,0,1)).normalized(),1.25,w=.26);render('/tmp/r/i_greatsword.png')
m=Image.open('/home/claude/game/img/items.webp').convert('RGBA')
if m.width==1920:
    W=Image.new('RGBA',(2016,96));W.paste(m,(0,0));W.paste(Image.open('/tmp/r/i_greatsword.png').resize((96,96),Image.LANCZOS),(1920,0));W.save('/home/claude/game/img/items.webp',quality=88)
