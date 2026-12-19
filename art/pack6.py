import os
from PIL import Image
from packi import sheet,miss,I
from skel import CLS_,NM5,who
for n in CLS_+NM5:
    c=who(n)[0];sheet(f'a_{c}_{n+"sk" if n in NM5 else "sk"}',[f'/tmp/sk/{n}_{j}' for j in(0,1)],1024,2,True,80)
import tpack3 as T
nm={who(n)[0]:n+'sk' for n in NM5}
for c in CLS_:T.go((c,4,['sk']+([nm[c]] if c in nm else [])))
print('miss',miss,len(os.listdir(I)))
