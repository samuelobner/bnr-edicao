"""Motor de legendas e motion da skill BNR Edição de Conteúdos (Samuel Óbner / BNR Films).
Coordenadas em base 1080x1920; tudo é multiplicado por K para 4K."""
import os, math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WORK = os.environ.get('BNR_WORK', os.getcwd()).rstrip('/') + '/'
FONTS = os.environ.get('BNR_FONTS', WORK + 'fonts/').rstrip('/') + '/'
FPS = 30000 / 1001
# Paleta: o padrão abaixo é só ponto de partida. Cada cliente tem a dele em
# <pasta de trabalho>/paleta.json (modelo em exemplos/paleta_exemplo.json).
# Nunca reaproveitar a paleta de um cliente em outro.
PALETA_PADRAO = dict(
    texto_escuro=[58, 42, 32], texto_claro=[246, 238, 222],
    chave_escura=[[46, 29, 18], [138, 92, 48]], chave_clara=[[236, 202, 150], [176, 128, 70]],
    destaque=[196, 148, 90], fundo_assinatura=[230, 221, 198],
    fonte_linha='Montserrat[wght].ttf', fonte_chave='PlayfairDisplay-Italic[wght].ttf', fonte_numero='Montserrat[wght].ttf')
def _carregar_paleta():
    p = dict(PALETA_PADRAO)
    caminho = os.environ.get('BNR_PALETA', WORK + 'paleta.json')
    if os.path.exists(caminho):
        with open(caminho, encoding='utf-8') as fh:
            p.update({k: v for k, v in json.load(fh).items() if not k.startswith('_')})
    return p
PAL = _carregar_paleta()
T = lambda c: tuple(int(v) for v in c)
ESP = T(PAL['texto_escuro']); CREAM = T(PAL['texto_claro'])
DK1, DK2 = T(PAL['chave_escura'][0]), T(PAL['chave_escura'][1])
GOLD2, GOLD1 = T(PAL['chave_clara'][0]), T(PAL['chave_clara'][1])
ACC = T(PAL['destaque']); BEIGE = T(PAL['fundo_assinatura'])
F_LINHA, F_CHAVE, F_NUM = PAL['fonte_linha'], PAL['fonte_chave'], PAL['fonte_numero']

def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_io(t): t = max(0.0, min(1.0, t)); return 3 * t * t - 2 * t * t * t
def lerp(a, b, t): return a + (b - a) * t

class Engine:
    def __init__(self, cfg):
        self.c = cfg
        self.W, self.H = cfg['W'], cfg['H']
        self.K = self.W / 1080
        self.fc = {}
        self.E = []
        self.num_cache = {}
        self._build()
        yy, xx = np.mgrid[0:self.H, 0:self.W]
        v = 1 - cfg.get('vig', 0.22) * (((xx - self.W / 2) / (self.W / 2)) ** 2 + ((yy - self.H * 0.45) / (self.H * 0.6)) ** 2)
        self.vig = np.clip(v, 0.72, 1.0)[..., None].astype(np.float32)
        self.rng = np.random.default_rng(7)
        self.sig = self._sig_plate()

    # ---------- fonts / sprites ----------
    def font(self, name, size, wght):
        key = (name, size, wght)
        if key not in self.fc:
            f = ImageFont.truetype(FONTS + name, int(size * self.K))
            try: f.set_variation_by_axes([wght])
            except Exception: pass
            self.fc[key] = f
        return self.fc[key]

    def text_sprite(self, txt, fnt, fill=None, grad=None, glow=None, shadow=None, track=0):
        K = self.K; pad = int(60 * K)
        d0 = ImageDraw.Draw(Image.new('L', (10, 10)))
        widths = [d0.textlength(c, font=fnt) for c in txt]
        tw = int(sum(widths) + track * K * (len(txt) - 1))
        asc, desc = fnt.getmetrics(); th = asc + desc
        w, h = tw + 2 * pad, th + 2 * pad
        mask = Image.new('L', (w, h), 0); d = ImageDraw.Draw(mask)
        if track:
            x = pad
            for c, cw in zip(txt, widths): d.text((x, pad), c, font=fnt, fill=255); x += cw + track * K
        else:
            d.text((pad, pad), txt, font=fnt, fill=255)
        if grad:
            col = Image.new('RGB', (1, h))
            for y in range(h):
                t = min(1, max(0, (y - pad) / max(1, th)))
                col.putpixel((0, y), tuple(int(lerp(grad[0][i], grad[1][i], t)) for i in range(3)))
            col = col.resize((w, h))
        else:
            col = Image.new('RGB', (w, h), fill)
        out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        if glow:
            gc, ga, gr = glow
            gm = mask.filter(ImageFilter.GaussianBlur(gr * K)).point(lambda v: int(v * ga))
            out.paste(Image.new('RGBA', (w, h), gc + (255,)), (0, 0), gm)
        if shadow:
            sc, sa, sr, sy = shadow
            sm = Image.new('L', (w, h), 0); sm.paste(mask, (0, int(sy * K)))
            sm = sm.filter(ImageFilter.GaussianBlur(sr * K)).point(lambda v: int(v * sa))
            out.paste(Image.new('RGBA', (w, h), sc + (255,)), (0, 0), sm)
        layer = col.convert('RGBA'); layer.putalpha(mask)
        return Image.alpha_composite(out, layer)

    def pill(self, txt, dark=True):
        K = self.K; f = self.font(F_LINHA, 46, 600)
        d0 = ImageDraw.Draw(Image.new('L', (10, 10)))
        tw = int(d0.textlength(txt, font=f)); ph, padx, dot = int(104 * K), int(44 * K), int(34 * K)
        w = tw + 2 * padx + dot + int(22 * K); pad = int(40 * K)
        im = Image.new('RGBA', (w + 2 * pad, ph + 2 * pad), (0, 0, 0, 0))
        gm = Image.new('L', im.size, 0)
        ImageDraw.Draw(gm).rounded_rectangle((pad, pad, pad + w, pad + ph), radius=ph // 2, fill=150)
        im.paste(Image.new('RGBA', im.size, ACC + (255,)), (0, 0), gm.filter(ImageFilter.GaussianBlur(22 * K)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((pad, pad, pad + w, pad + ph), radius=ph // 2, fill=ESP + (238,), outline=ACC + (255,), width=max(2, int(3 * K)))
        cx, cy = pad + padx + dot // 2, pad + ph // 2
        d.ellipse((cx - dot // 2, cy - dot // 2, cx + dot // 2, cy + dot // 2), fill=ACC + (255,))
        r = int(7 * K); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ESP + (255,))
        asc, desc = f.getmetrics()
        d.text((pad + padx + dot + int(22 * K), pad + (ph - asc - desc) // 2 + int(2 * K)), txt, font=f, fill=CREAM)
        return im

    def card(self, top, name, sub):
        """Cartão de vidro claro para identificação no depoimento."""
        K = self.K
        f1 = self.font(F_LINHA, 26, 700)
        f2 = self.font(F_CHAVE, 66, 700)
        f3 = self.font(F_LINHA, 30, 500)
        d0 = ImageDraw.Draw(Image.new('L', (10, 10)))
        tr = 5 * K
        w1 = sum(d0.textlength(c, font=f1) for c in top) + tr * (len(top) - 1)
        w = int(max(w1, d0.textlength(name, font=f2) if name else 0, d0.textlength(sub, font=f3)) + 2 * 46 * K)
        h = int((178 if name else 120) * K); pad = int(50 * K)
        im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        sh = Image.new('L', im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((pad, pad + int(10 * K), pad + w, pad + h + int(10 * K)), radius=int(30 * K), fill=90)
        im.paste(Image.new('RGBA', im.size, (40, 28, 20, 255)), (0, 0), sh.filter(ImageFilter.GaussianBlur(24 * K)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((pad, pad, pad + w, pad + h), radius=int(30 * K), fill=(250, 245, 236, 236), outline=ACC + (255,), width=max(2, int(2 * K)))
        x0 = pad + int(46 * K); y = pad + int(30 * K)
        x = x0
        for c in top:
            d.text((x, y), c, font=f1, fill=ACC); x += d0.textlength(c, font=f1) + tr
        y += int(42 * K)
        if name:
            d.text((x0, y - int(8 * K)), name, font=f2, fill=DK1); y += int(78 * K)
        d.text((x0, y), sub, font=f3, fill=ESP)
        return im

    # ---------- elements ----------
    def fit(self, name, t, size, wght, maxw=920):
        f = self.font(name, size, wght)
        w = ImageDraw.Draw(Image.new('L', (10, 10))).textlength(t, font=f) / self.K
        if w > maxw: size = int(size * maxw / w); f = self.font(name, size, wght)
        return f
    def S(self, t, color='dark'):
        f = self.fit(F_LINHA, t, 58, 700)
        if color == 'dark':
            return self.text_sprite(t, f, ESP, glow=((255, 250, 240), 0.85, 14))
        return self.text_sprite(t, f, CREAM, glow=((18, 12, 8), 0.62, 20), shadow=((10, 7, 5), 0.8, 4, 3))
    def Kw(self, t, size=168, color='dark'):
        t = t.replace('₂', '2')
        f = self.fit(F_CHAVE, t, size, 800)
        if color == 'dark':
            return self.text_sprite(t, f, grad=(DK1, DK2), glow=((255, 248, 236), 0.6, 16))
        return self.text_sprite(t, f, grad=(GOLD2, GOLD1), glow=((18, 12, 8), 0.6, 22), shadow=((10, 7, 5), 0.75, 5, 4))
    def N(self, t, size=170, shadow=False, track=0):
        f = self.font(F_NUM, size, 900)
        if shadow:
            return self.text_sprite(t, f, grad=(DK1, DK2), shadow=((40, 28, 20), 0.35, 18, 8), track=track)
        return self.text_sprite(t, f, grad=(DK1, DK2), glow=((255, 248, 236), 0.9, 20), track=track)

    def add(self, sp, x, y, tin, tout, kind='s', behind=False, group=None, maxw=1000):
        K = self.K
        if sp.width > maxw * K + 120 * K:
            k = (maxw * K + 120 * K) / sp.width
            sp = sp.resize((int(sp.width * k), int(sp.height * k)), Image.LANCZOS)
        self.E.append(dict(sp=sp, x=x * K, y=y * K, tin=tin, tout=tout, kind=kind, behind=behind, group=group))

    def _build(self):
        for el in self.c['elements']:
            t = el['t']
            if t == 'S': sp = self.S(el['txt'], el.get('color', 'dark'))
            elif t == 'K': sp = self.Kw(el['txt'], el.get('size', 168), el.get('color', 'dark'))
            elif t == 'N': sp = self.N(el['txt'], el.get('size', 170), el.get('behind', False), el.get('track', 0))
            elif t == 'P': sp = self.pill(el['txt'])
            elif t == 'CARD': sp = self.card(el['top'], el.get('name'), el['sub'])
            kind = {'S': 's', 'K': 'k', 'N': 'n', 'P': 'p', 'CARD': 'c'}[t]
            self.add(sp, el['x'], el['y'], el['in'], el['out'], kind, el.get('behind', False), el.get('g'), el.get('maxw', 1000))

    def num_sprite(self, v, fmt):
        if v not in self.num_cache:
            self.num_cache[v] = self.N(fmt % v, self.c['count']['size'], True)
        return self.num_cache[v]

    def state(self, e, f):
        tin, tout = e['tin'], e['tout']
        if f < tin or f > tout: return None
        k = e['kind']
        din = {'s': 5, 'k': 8, 'n': 6, 'p': 7, 'c': 12}[k]
        p = (f - tin) / din
        if k == 'k':
            sc = lerp(0.72, 1.07, ease_out(p / 0.6)) if p < 0.6 else lerp(1.07, 1.0, ease_io((p - 0.6) / 0.4))
        elif k == 'n': sc = lerp(1.45, 1.0, ease_out(p))
        elif k == 'p': sc = lerp(0.5, 1.08, ease_out(p / 0.6)) if p < 0.6 else lerp(1.08, 1.0, ease_io((p - 0.6) / 0.4))
        elif k == 'c': sc = lerp(0.94, 1.0, ease_out(p))
        else: sc = lerp(1.22, 1.0, ease_out(p))
        a = ease_out(p * 1.4)
        blur = lerp(16 if k != 'c' else 10, 0, ease_out(p)) * self.K
        dy = (lerp(26, 0, ease_out(p)) if k in 's' else (lerp(40, 0, ease_out(p)) if k == 'c' else 0)) * self.K
        q = (tout - f) / (6.0 if k == 'c' else 3.0)
        if q < 1:
            a *= max(0, q); blur = max(blur, (1 - q) * 12 * self.K); sc *= lerp(1.04, 1.0, q)
        if e['group'] is not None and k == 's':
            newer = [o['tin'] for o in self.E if o['group'] == e['group'] and o['tin'] > tin and o['tin'] <= f]
            if newer: a *= lerp(1, 0.42, min(1, (f - min(newer)) / 4))
        return sc, a, blur, dy

    def place(self, canvas, sp, cx, cy, sc, a, blur):
        if a <= 0.01: return
        im = sp
        if abs(sc - 1) > 0.002: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
        if blur > 0.4: im = im.filter(ImageFilter.GaussianBlur(blur))
        if a < 0.999:
            al = im.getchannel('A').point(lambda v: int(v * a)); im = im.copy(); im.putalpha(al)
        canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

    # ---------- camera ----------
    def camera(self, f):
        s = 1.0
        for seg in self.c['cam']:
            f0, f1, s0, s1, mode = seg
            if f0 <= f < f1:
                t = (f - f0) / max(1, f1 - f0)
                if mode == 'punch': t = ease_out((f - f0) / 4.0)
                elif mode == 'snap': t = ease_out((f - f0) / 5.0)
                else: t = ease_io(t)
                s = lerp(s0, s1, t)
        amp = self.c.get('shake', 1.0)
        sx = amp * (3.0 * math.sin(f * 0.21) + 2.0 * math.sin(f * 0.53 + 1.3))
        sy = amp * (2.6 * math.sin(f * 0.17 + 0.7) + 1.6 * math.sin(f * 0.47))
        for t0, a in self.c.get('impacts', []):
            if t0 <= f < t0 + 9:
                k = 1 - (f - t0) / 9
                sx += a * k * math.sin((f - t0) * 2.6); sy += a * 0.7 * k * math.cos((f - t0) * 3.1)
        return s, sx * self.K, sy * self.K

    def cam_apply(self, img, s, sx, sy):
        px, py = self.c.get('pivot', (0.58, 0.30)); px *= self.W; py *= self.H
        a = 1 / s
        return img.transform((self.W, self.H), Image.AFFINE, (a, 0, px - a * px - sx * a, 0, a, py - a * py - sy * a), resample=Image.BICUBIC)

    def look(self, img, f):
        arr = np.asarray(img).astype(np.float32)
        d = 0.0
        for a, b, mode in self.c.get('desat', []):
            if a <= f < b:
                d = ease_io((f - a) / (b - a)) if mode == 'in' else 1 - (f - a) / (b - a)
        if d > 0:
            g = arr.mean(axis=2, keepdims=True)
            arr = arr * (1 - 0.8 * d) + g * 0.8 * d; arr *= (1 - 0.12 * d)
        arr *= self.vig
        arr += self.rng.normal(0, self.c.get('grain', 4.2), (self.H, self.W, 1)).astype(np.float32)
        fl = 0
        for t0, n in self.c.get('flashes', []):
            if t0 <= f < t0 + n: fl = max(fl, 1 - (f - t0) / n)
        if fl: arr = arr * (1 - 0.75 * fl) + 255 * 0.75 * fl
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    def _sig_plate(self):
        W, H = self.W, self.H
        plate = Image.new('RGB', (W, H), BEIGE)
        caminho = self.c.get('logo', WORK + 'logo.png')
        if not os.path.exists(caminho):
            return plate  # sem logo (ex.: legendas para o DaVinci): placa lisa, a assinatura é do editor
        logo = Image.open(caminho).convert('RGBA')
        lw = int(570 * self.K); lh = int(logo.height * lw / logo.width)
        logo = logo.resize((lw, lh), Image.LANCZOS)
        plate.paste(logo, ((W - lw) // 2, int(957 * self.K) - lh // 2), logo)
        return plate

    # ---------- frame ----------
    def frame(self, f, src, matte):
        c = self.c; NF = c['nfoot']
        s, sx, sy = self.camera(min(f, NF - 1))
        bg = self.cam_apply(src, s, sx, sy).convert('RGBA')
        behind = [e for e in self.E if e['behind'] and self.state(e, f)]
        cnt = c.get('count')
        cnt_on = cnt and cnt['in'] <= f <= cnt['out']
        canvas = bg.copy()
        if (behind or cnt_on):
            if cnt_on:
                t0, t1 = cnt['in'], cnt['land']
                v = int(round(cnt['to'] * ease_out((f - t0) / (t1 - t0)))) if f < t1 else cnt['to']
                sc = lerp(1.35, 1.0, ease_out((f - t0) / 6))
                if f >= t1:
                    p = (f - t1) / 7; sc = lerp(1.12, 1.0, ease_out(p)) if p < 1 else 1.0
                a = ease_out((f - t0) / 4)
                if f > cnt['out'] - 4: a *= max(0, (cnt['out'] - f) / 4)
                self.place(canvas, self.num_sprite(v, cnt['fmt']), cnt['x'] * self.K, cnt['y'] * self.K, sc, a, lerp(10, 0, ease_out((f - t0) / 5)) * self.K)
            for e in behind:
                sc, a, bl, dy = self.state(e, f)
                self.place(canvas, e['sp'], e['x'], e['y'] + dy, sc, a, bl)
            if matte is not None:
                m = matte.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
                m = m.resize((self.W, self.H), Image.BICUBIC)
                m = self.cam_apply(m.convert('RGB'), s, sx, sy).convert('L')
                person = bg.copy(); person.putalpha(m)
                canvas = Image.alpha_composite(canvas, person)
        for e in self.E:
            if e['behind']: continue
            st = self.state(e, f)
            if st: self.place(canvas, e['sp'], e['x'], e['y'] + st[3], st[0], st[1], st[2])
        out = self.look(canvas.convert('RGB'), min(f, NF - 1))
        S0, T = c['sig'], c['total']
        if f >= S0:
            p = ease_io((f - S0) / 14)
            z = 1.0 + 0.03 * (f - S0) / (T - S0)
            W, H = self.W, self.H
            sg = self.sig.resize((int(W * z), int(H * z)), Image.BICUBIC)
            sg = sg.crop(((sg.width - W) // 2, (sg.height - H) // 2, (sg.width - W) // 2 + W, (sg.height - H) // 2 + H))
            out = Image.blend(out, sg, p)
            glow = 0.6 * math.sin(math.pi * min(1, (f - S0) / 14))
            if glow > 0: out = Image.blend(out, Image.new('RGB', (W, H), (255, 252, 244)), glow * 0.6)
            if f > T - 12: out = Image.blend(out, Image.new('RGB', (W, H), (0, 0, 0)), (f - (T - 12)) / 12)
        return out

def need_matte(cfg):
    fr = set()
    for el in cfg['elements']:
        if el.get('behind'): fr.update(range(el['in'], el['out'] + 1))
    if cfg.get('count'): fr.update(range(cfg['count']['in'], cfg['count']['out'] + 1))
    return sorted(f for f in fr if f < cfg['nfoot'])
