import sys, os, json, subprocess, importlib, math
import numpy as np
from PIL import Image
import engine
sys.path.insert(0, engine.WORK)  # acha cfg_<nome>.py na pasta de trabalho
from engine import FPS

name = sys.argv[1]
step = sys.argv[2] if len(sys.argv) > 2 else 'all'
cfg = importlib.import_module('cfg_' + name).CFG
W, H = cfg['W'], cfg['H']
base = cfg['base']
os.makedirs('work/' + name, exist_ok=True)
wd = 'work/' + name

def matte_step():
    from rembg import new_session, remove
    fr = engine.need_matte(cfg)
    mdir = wd + '/matte'; os.makedirs(mdir, exist_ok=True)
    todo = [f for f in fr if not os.path.exists('%s/%04d.png' % (mdir, f))]
    if not todo: return
    # extract frames at 1080 for those indices (ranges)
    tdir = wd + '/mf'; os.makedirs(tdir, exist_ok=True)
    rng = []
    for f in todo:
        if rng and f == rng[-1][1] + 1: rng[-1][1] = f
        else: rng.append([f, f])
    for a, b in rng:
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', base, '-vf',
                        'select=between(n\\,%d\\,%d),scale=1080:1920' % (a, b), '-vsync', '0', '-start_number', str(a), tdir + '/%04d.png'], check=True)
    s = new_session('u2net_human_seg')
    for f in todo:
        remove(Image.open('%s/%04d.png' % (tdir, f)), session=s, only_mask=True).save('%s/%04d.png' % (mdir, f))

def render_seg(a, b, out):
    E = engine.Engine(cfg)
    NF = cfg['nfoot']
    dec = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', base, '-vf', 'select=between(n\\,%d\\,%d)' % (a, min(b, NF) - 1),
                            '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE) if a < NF else None
    enc = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
                            '-r', '30000/1001', '-i', '-', '-c:v', 'libx264', '-preset', 'medium'] + (['-b:v', '45M', '-maxrate', '60M', '-bufsize', '90M'] if W > 1500 else ['-b:v', '16M', '-maxrate', '22M', '-bufsize', '32M']) + ['-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    last = None
    for f in range(a, b):
        if f < NF and dec:
            buf = dec.stdout.read(W * H * 3)
            if len(buf) == W * H * 3: last = Image.frombuffer('RGB', (W, H), buf)
        if last is None:
            last = Image.open(cfg['lastframe']).convert('RGB').resize((W, H)) if cfg.get('lastframe') else Image.new('RGB', (W, H))
        mp = '%s/matte/%04d.png' % (wd, min(f, NF - 1))
        matte = Image.open(mp).convert('L') if os.path.exists(mp) else None
        enc.stdin.write(E.frame(f, last, matte).tobytes())
    enc.stdin.close(); enc.wait()
    if dec: dec.stdout.close(); dec.wait()

def video_step():
    T = cfg['total']; mid = T // 2
    if T > 600: parts = [(0, T // 3), (T // 3, 2 * T // 3), (2 * T // 3, T)]
    else: parts = [(0, mid), (mid, T)]
    procs = []
    for i, (a, b) in enumerate(parts):
        procs.append(subprocess.Popen([sys.executable, '-c',
            'import run_seg; run_seg.go(%r,%d,%d,%r)' % (name, a, b, '%s/seg%d.mp4' % (wd, i))]))
    for p in procs: p.wait()
    with open(wd + '/list.txt', 'w') as fh:
        for i in range(len(parts)): fh.write("file 'seg%d.mp4'\n" % i)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', wd + '/list.txt', '-c', 'copy', wd + '/video.mp4'], check=True)

def audio_step():
    T = cfg['total'] / FPS
    SF = engine.WORK + 'sfx/'
    ins = ['-i', base, '-ss', str(cfg['music_off']), '-i', SF + 'music.mp3']
    fc = ['[0:a]apad=whole_dur=%.3f[v]' % T,
          '[1:a]atrim=0:%.3f,asetpts=PTS-STARTPTS,volume=%ddB,afade=t=in:d=0.6,afade=t=out:st=%.3f:d=1.4[m]' % (T, cfg.get('music_db', -25), T - 1.4)]
    labels = []
    def dur(fn): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SF + fn]).decode())
    for i, ev in enumerate(cfg['sfx']):
        f, fn, db = ev[0], ev[1], ev[2]; trim = ev[3] if len(ev) > 3 else None
        ins += ['-i', SF + fn]; idx = i + 2
        if f == 'riser':
            d = dur(fn); seg = 1.0; st = trim / FPS - seg
            ch = '[%d:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,volume=%ddB,adelay=%d|%d[s%d]' % (idx, d - seg - 0.05, d - 0.05, db, st * 1000, st * 1000, i)
        else:
            tr = 'atrim=0:%.3f,afade=t=out:st=%.3f:d=0.15,' % (trim, trim - 0.15) if trim else ''
            t = f / FPS
            ch = '[%d:a]%sasetpts=PTS-STARTPTS,volume=%ddB,adelay=%d|%d[s%d]' % (idx, tr, db, t * 1000, t * 1000, i)
        fc.append(ch); labels.append('[s%d]' % i)
    fc.append('[v][m]' + ''.join(labels) + 'amix=inputs=%d:normalize=0:duration=first[out]' % (2 + len(labels)))
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '48000', '-ac', '2', wd + '/premix.wav'], check=True)
    # 2-pass loudnorm to -14
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', wd + '/premix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = 'loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true' % (js['input_i'], js['input_tp'], js['input_lra'], js['input_thresh'], js['target_offset'])
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', wd + '/premix.wav', '-af', af, '-ar', '48000', wd + '/mix.wav'], check=True)

def mux_step():
    os.makedirs(engine.WORK + 'out', exist_ok=True); out = engine.WORK + 'out/' + cfg['outname']
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', wd + '/video.mp4', '-i', wd + '/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', out], check=True)
    print(out)

if step in ('all', 'matte'): matte_step()
if step in ('all', 'video'): video_step()
if step in ('all', 'audio'): audio_step()
if step in ('all', 'mux'): mux_step()
