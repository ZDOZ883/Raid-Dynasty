import os,sys
from PIL import Image
from packi import sheet,miss,I
C=dict(bel='paladin',coy='rogue',vin='druid',mec='ranger',wyn='warlock',phi='knight')
for n in('bel','coy','vin','mec','phi'):sheet(f'w_{C[n]}_{n}',[f'/tmp/hw/{n}_{t}' for t in range(5)],2560,3)
for n in('bel','coy','mec','wyn','phi'):sheet(f'a_{C[n]}_{n}x',[f'/tmp/hf/{C[n]}_{n}_{j}' for j in(0,1)],1024,2,True,80)
sheet('a_paladin_bel',['/tmp/d6/paladin_bel_0','/tmp/d6/paladin_bel_1'],1024,2,True,80)
sheet('a_knight_phi',['/tmp/d6/knight_phi_0','/tmp/d6/knight_phi_1'],1024,2,True,80)
print('miss',miss,len(os.listdir(I)))
