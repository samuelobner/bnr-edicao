# Exemplo de conteúdo curto (gancho em 2 níveis, número gigante atrás da pessoa, punch na palavra-chave).
# Textos fictícios. Tempos em quadros a 29,97 da base. Ver referencias/08-legendas-e-motor.md.
CFG = dict(W=2160, H=3840, base='C1.mp4', nfoot=290, sig=280, total=354, pivot=(0.66, 0.22), music_off=60,
 outname='Conteudo 1 - Exemplo v2.mp4',
 elements=[
  dict(t='S', txt='Sabe por que o seu', x=540, y=1270, **{'in': 7, 'out': 58}, g=1),
  dict(t='S', txt='vídeo não prende', x=540, y=1365, **{'in': 25, 'out': 58}, g=1),
  dict(t='S', txt='ninguém até o', x=540, y=1290, **{'in': 59, 'out': 148}, g=2),
  dict(t='N', txt='SEGUNDO', size=150, track=4, x=330, y=540, **{'in': 86, 'out': 148}, maxw=560),
  dict(t='N', txt='3', size=430, x=330, y=850, **{'in': 92, 'out': 148}, behind=True),
  dict(t='S', txt='e a pessoa', x=540, y=1395, **{'in': 128, 'out': 148}, g=2),
  dict(t='K', txt='desiste,', size=170, x=540, y=1360, **{'in': 150, 'out': 189}),
  dict(t='S', txt='porque', x=540, y=1490, **{'in': 172, 'out': 189}),
  dict(t='S', txt='você deixou o gancho', x=540, y=1260, **{'in': 190, 'out': 278}, g=3),
  dict(t='K', txt='para depois.', size=140, x=540, y=1375, **{'in': 234, 'out': 278}, g=3),
 ],
 cam=[(0,86,1.0,1.04,'io'),(86,150,1.04,1.07,'io'),(150,190,1.07,1.17,'punch'),(190,196,1.17,1.0,'snap'),(196,999,1.0,1.06,'io')],
 impacts=[(86,12),(150,14)], flashes=[(150,2)],
 sfx=[(0,'NGTVST - Whoosh 2.wav',-23),(84,'NGTVST - Whoosh 3.wav',-18),(86,'cinematic-hit-159487.mp3',-18),(148,'NGTVST - Whoosh 2.wav',-20),(150,'NGTVST - Hit 1.wav',-17),(190,'NGTVST - Whoosh 2.wav',-24),(234,'pop-sound-effect-226108.mp3',-20),(278,'ambient-pad-logo-185795.mp3',-15)])
