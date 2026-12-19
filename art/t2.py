import sys;sys.path.insert(0,'.')
from mons import *
reset();setup(256,256,16)
for i,n in enumerate(MON):
    clear();mstage(n in BOSS);mon(n,['idle','hit'][i%2]);render(f'/tmp/t/m{i}.png')
for i,(c,s) in enumerate([('cleric','human'),('barbarian','orc'),('wizard','dwarf'),('druid','halfling')]):
    clear();stage();hero(c,s,POSES[(i+1)%3]);render(f'/tmp/t/m{20+i}.png')
