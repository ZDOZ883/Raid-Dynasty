import sys;sys.path.insert(0,'.')
from heroes import *
reset();setup(200,200,14);L=[]
for c in('monk','sorcerer','artificer','warden'):
    for s,p in(('human','idle'),('orc','wind'),('gnome','hit'),('drake','idle'),('giant','hit'),('cat','wind')):L.append((c,s,p))
for c in('knight','wizard','ranger','barbarian','rogue','druid'):
    for s,p in(('gnome','idle'),('drake','hit'),('giant','idle'),('cat','idle')):L.append((c,s,p))
for i,(c,s,p) in enumerate(L):
    clear();stage();b=hero(c,s,p)
    if p=='hit':b.root.location.x-=.34
    render(f'/tmp/t/n{i}.png')
