# Exemplo de conteúdo curto com pill (selo), contagem até 31%, perda de cor (suspense) e revelação atrás da pessoa.
# Textos fictícios. Ver referencias/08-legendas-e-motor.md.
CFG = dict(W=2160, H=3840, base='C3.mp4', nfoot=370, sig=358, total=432, pivot=(0.58, 0.30), music_off=30,
 outname='Conteudo 3 - Exemplo v2.mp4',
 elements=[
  dict(t='S', txt='Qual o', x=540, y=1290, **{'in': 1, 'out': 34}, g=1),
  dict(t='K', txt='erro', x=540, y=1400, **{'in': 4, 'out': 34}, g=1),
  dict(t='S', txt='que os editores', x=540, y=1290, **{'in': 35, 'out': 91}, g=11),
  dict(t='K', txt='mais cometem', size=180, x=540, y=1405, **{'in': 63, 'out': 91}, g=11),
  dict(t='S', txt='na hora de entregar um', x=540, y=1280, **{'in': 92, 'out': 146}, g=2),
  dict(t='N', txt='REELS?', size=170, x=540, y=1395, **{'in': 108, 'out': 146}, g=2),
  dict(t='P', txt='Legenda sem revisão', x=470, y=1240, **{'in': 152, 'out': 238}),
  dict(t='S', txt='Mas qual é que você', x=540, y=1235, **{'in': 248, 'out': 318}, g=4),
  dict(t='K', txt='realmente', x=540, y=1360, **{'in': 274, 'out': 318}, g=4),
  dict(t='S', txt='tem que evitar?', x=540, y=1505, **{'in': 288, 'out': 318}, g=4),
  dict(t='N', txt='PRESSA', size=205, track=6, x=540, y=760, **{'in': 329, 'out': 366}, behind=True),
 ],
 count=dict(**{'in': 184, 'land': 203, 'out': 240}, to=31, fmt='%d%%', size=290, x=300, y=800),
 cam=[(0,104,1.0,1.05,'io'),(104,146,1.05,1.16,'punch'),(146,152,1.16,1.0,'snap'),(152,248,1.0,1.045,'io'),(248,274,1.045,1.065,'io'),(274,307,1.065,1.15,'punch'),(307,329,1.15,1.24,'io'),(329,999,1.24,1.04,'snap')],
 impacts=[(108,10),(203,12),(274,8),(329,22)], desat=[(300,329,'in'),(329,337,'out')], flashes=[(108,2),(329,3)],
 sfx=[(0,'NGTVST - Whoosh 2.wav',-20),(63,'NGTVST - Whoosh 2.wav',-24),(102,'NGTVST - Whoosh 3.wav',-17),(108,'NGTVST - Hit 1.wav',-24),(146,'NGTVST - Whoosh 2.wav',-24),(152,'pop-sound-effect-226108.mp3',-16),(184,'digi counting.wav',-24,0.62),(203,'cinematic-hit-159487.mp3',-17),(274,'NGTVST - Whoosh 2.wav',-21),('riser','NGTVST - Riser 2.wav',-20,329),(329,'NGTVST - Hit 1.wav',-12),(356,'ambient-pad-logo-185795.mp3',-15)])
