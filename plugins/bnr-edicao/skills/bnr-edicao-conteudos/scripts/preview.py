import sys, importlib, subprocess, io
from PIL import Image
import engine
sys.path.insert(0, engine.WORK)  # acha cfg_<nome>.py na pasta de trabalho
name=sys.argv[1]; fs=[int(x) for x in sys.argv[2].split(',')]
cfg=importlib.import_module('cfg_'+name).CFG
E=engine.Engine(cfg); W,H=cfg['W'],cfg['H']
ims=[]
for f in fs:
    ff=min(f,cfg['nfoot']-1)
    raw=subprocess.check_output(['ffmpeg','-hide_banner','-loglevel','error','-i',cfg['base'],'-vf','select=eq(n\\,%d)'%ff,'-vsync','0','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
    src=Image.frombuffer('RGB',(W,H),raw)
    import os
    mp='work/%s/matte/%04d.png'%(name,ff)
    m=Image.open(mp).convert('L') if os.path.exists(mp) else None
    ims.append(E.frame(f,src,m).resize((270,480)))
c=Image.new('RGB',(270*len(ims),480))
for i,im in enumerate(ims): c.paste(im,(i*270,0))
c.save('pv_%s.jpg'%name,quality=88)
