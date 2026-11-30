# Gera o ícone de girassol (original) em PNG para o Android e em SVG para o logo do app.
import math, os, sys
from PIL import Image, ImageDraw

BG = (0xF7, 0xEE, 0xFC)
BACK, FRONT, FRONT_SH = (0xF5, 0x9E, 0x1B), (0xFF, 0xD0, 0x3A), (0xFF, 0xBE, 0x1E)
C1, C2, SEED = (0x7A, 0x48, 0x28), (0x5C, 0x33, 0x1C), (0xA6, 0x6E, 0x3C)

def petal(cx, cy, ang, rin, rout, w, n=24):
    L, R = [], []
    for i in range(n + 1):
        t = i / n
        r = rin + (rout - rin) * t
        hw = w * (math.sin(math.pi * min(t, 0.999)) ** 0.75)
        px, py = cx + r * math.cos(ang), cy + r * math.sin(ang)
        nx, ny = -math.sin(ang), math.cos(ang)
        L.append((px + nx * hw, py + ny * hw)); R.append((px - nx * hw, py - ny * hw))
    return L + R[::-1]

def half(cx, cy, ang, rin, rout, w, n=24):  # metade do pétala (sombra)
    pts = []
    for i in range(n + 1):
        t = i / n
        r = rin + (rout - rin) * t
        hw = w * (math.sin(math.pi * min(t, 0.999)) ** 0.75)
        nx, ny = -math.sin(ang), math.cos(ang)
        pts.append((cx + r * math.cos(ang) - nx * hw, cy + r * math.sin(ang) - ny * hw))
    for i in range(n, -1, -1):
        t = i / n
        r = rin + (rout - rin) * t
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts

def shapes(s, scale=1.0):
    """Retorna lista de (cor, tipo, dados) em coordenadas 0..s"""
    c = s / 2; k = s * scale; out = []
    for i in range(12):
        a = math.radians(i * 30 + 15)
        out.append((BACK, 'poly', petal(c, c, a, k*0.10, k*0.47, k*0.085)))
    for i in range(12):
        a = math.radians(i * 30)
        out.append((FRONT, 'poly', petal(c, c, a, k*0.10, k*0.41, k*0.085)))
        out.append((FRONT_SH, 'poly', half(c, c, a, k*0.10, k*0.41, k*0.085)))
    out.append((C1, 'circle', (c, c, k*0.175)))
    out.append((C2, 'circle', (c, c, k*0.145)))
    g = math.pi * (3 - math.sqrt(5))
    for i in range(1, 46):
        r = k*0.128 * math.sqrt(i / 45); a = i * g
        out.append((SEED, 'circle', (c + r*math.cos(a), c + r*math.sin(a), k*0.0115)))
    return out

def png(size, scale=1.0, bg='round', path=None):
    S = size * 4
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bg == 'round': d.rounded_rectangle([0, 0, S-1, S-1], radius=int(S*0.22), fill=BG)
    elif bg == 'circle': d.ellipse([0, 0, S-1, S-1], fill=BG)
    for col, t, data in shapes(S, scale):
        if t == 'poly': d.polygon(data, fill=col)
        else:
            x, y, r = data; d.ellipse([x-r, y-r, x+r, y+r], fill=col)
    im = im.resize((size, size), Image.LANCZOS)
    if path: im.save(path)
    return im

def svg(scale=0.98):
    hexc = lambda c: '#%02x%02x%02x' % c
    parts = []
    for col, t, data in shapes(100, scale):
        if t == 'poly': parts.append(f'<path fill="{hexc(col)}" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in data) + 'Z"/>')
        else:
            x, y, r = data; parts.append(f'<circle fill="{hexc(col)}" cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>')
    return '<svg viewBox="0 0 100 100" aria-hidden="true">' + ''.join(parts) + '</svg>'

if __name__ == '__main__':
    res = sys.argv[1]
    dens = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
    for dn, f in dens.items():
        png(int(48*f), 0.92, 'round', f'{res}/mipmap-{dn}/ic_launcher.png')
        png(int(48*f), 0.86, 'circle', f'{res}/mipmap-{dn}/ic_launcher_round.png')
        png(int(108*f), 0.58, None, f'{res}/mipmap-{dn}/ic_launcher_foreground.png')
    for folder in os.listdir(res):
        p = f'{res}/{folder}/splash.png'
        if folder.startswith('drawable') and os.path.exists(p):
            w, h = Image.open(p).size
            im = Image.new('RGB', (w, h), (0xFC, 0xF2, 0xF9)); ic = png(int(min(w, h)*0.32), 0.92, 'round')
            im.paste(ic, ((w-ic.width)//2, (h-ic.height)//2), ic); im.save(p)
    png(512, 0.92, 'round', '/tmp/girassol512.png')
    open('/tmp/girassol.svg', 'w').write(svg())
