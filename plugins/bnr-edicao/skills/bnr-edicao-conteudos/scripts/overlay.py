"""Renderiza legendas animadas como sequências PNG com alfa (uma por linha) para montar dentro do DaVinci."""
import os, json, zipfile
from PIL import Image
import engine

import sys, importlib
# Uso: python3 overlay.py <nome>  -> lê ov_<nome>.py (lista ITEMS) da pasta de trabalho.
# Modelo em exemplos/ov_exemplo.py. Saída: overlays/<linha>/<linha>_0000.png + manifest.json + overlays.zip
nome = sys.argv[1] if len(sys.argv) > 1 else 'exemplo'
sys.path.insert(0, engine.WORK)
ITEMS = importlib.import_module('ov_' + nome).ITEMS
W, H = (getattr(importlib.import_module('ov_' + nome), 'TAMANHO', (2160, 3840)))

cfg = dict(W=W, H=H, elements=[], cam=[], nfoot=1, sig=10 ** 9, total=10 ** 9)
E = engine.Engine(cfg)
for nm, t, txt, col, x, y, a, b, g, size in ITEMS:
    if t == 'S': sp = E.S(txt, col)
    elif t == 'K': sp = E.Kw(txt, size or 168, col)
    else: sp = E.N(txt, size or 170)
    E.add(sp, x, y, a, b, {'S': 's', 'K': 'k', 'N': 'n'}[t], False, g)
    E.E[-1]['name'] = nm

root = engine.WORK + 'overlays_' + nome
os.makedirs(root, exist_ok=True)
manifest = []
for e in E.E:
    d = os.path.join(root, e['name']); os.makedirs(d, exist_ok=True)
    n = 0
    for f in range(e['tin'], e['tout'] + 1):
        canvas = Image.new('RGBA', (E.W, E.H), (0, 0, 0, 0))
        st = E.state(e, f)
        if st: E.place(canvas, e['sp'], e['x'], e['y'] + st[3], st[0], st[1], st[2])
        canvas.save(os.path.join(d, '%s_%04d.png' % (e['name'], n)), compress_level=6)
        n += 1
    manifest.append(dict(name=e['name'], start=e['tin'], frames=n))
json.dump(manifest, open(os.path.join(root, 'manifest.json'), 'w'), indent=1)
with zipfile.ZipFile(engine.WORK + 'overlays_' + nome + '.zip', 'w', zipfile.ZIP_STORED) as z:
    for dp, _, fs in os.walk(root):
        for fn in fs:
            p = os.path.join(dp, fn); z.write(p, os.path.relpath(p, root))
print(len(manifest), sum(m['frames'] for m in manifest))
