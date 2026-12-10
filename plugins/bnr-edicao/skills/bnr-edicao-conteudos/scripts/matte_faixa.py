import sys,os
from rembg import new_session, remove
from PIL import Image
a,b=int(sys.argv[1]),int(sys.argv[2])
s=new_session('u2net_human_seg')
for i in range(a,b+1):
    f='frames/%04d.png'%i; o='matte/%04d.png'%i
    if os.path.exists(o): continue
    remove(Image.open(f),session=s,only_mask=True).save(o)
