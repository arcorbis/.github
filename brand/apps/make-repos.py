import math
import os
from PIL import Image, ImageDraw, ImageChops, ImageFilter

S = 4
N = 512 * S
W, H, T = 112, 56, 22
CX, BX = 296, 116
YS = [150, 244, 338]

def sc(*pts):
    return [(x * S, y * S) for x, y in pts]

def rgba(hexc, a=255):
    h = hexc.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def vgrad(c1, c2, y1, y2):
    g = Image.linear_gradient("L").resize((N, max(1, int((y2 - y1) * S))))
    full = Image.new("L", (N, N), 0)
    full.paste(g, (0, int(y1 * S)))
    if y2 * S < N:
        full.paste(255, (0, int(y2 * S), N, N))
    return Image.composite(Image.new("RGBA", (N, N), rgba(c2)), Image.new("RGBA", (N, N), rgba(c1)), full)

def mask(pts):
    m = Image.new("L", (N, N), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m

def fill(im, pts, c1, c2, y1, y2):
    im.paste(vgrad(c1, c2, y1, y2), (0, 0), mask(pts))

def sheen(im, top_pts, y, k=0.22):
    band = mask(sc((CX - W - 40, y - 4), (CX - 20, y - H - 40), (CX + 20, y - H - 40), (CX - W + 20, y + 30)))
    m = ImageChops.multiply(band, mask(top_pts)).filter(ImageFilter.GaussianBlur(6 * S))
    m = m.point(lambda v: v * k)
    im.paste(Image.new("RGBA", (N, N), (255, 255, 255, 255)), (0, 0), ImageChops.multiply(m, mask(top_pts)))

def seg(d, a, b, color, w):
    d.line(sc(a, b), fill=color, width=int(w * S))
    r = w / 2
    for x, y in (a, b):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=color)

def dashed(d, a, b, color, w, dash=12, gap=9):
    L = math.dist(a, b)
    n = max(1, round((L + gap) / (dash + gap)))
    unit = L / (n * dash + (n - 1) * gap)
    dl, gl = dash * unit, gap * unit
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    t = 0.0
    for _ in range(n):
        p = (a[0] + ux * t, a[1] + uy * t)
        q = (a[0] + ux * (t + dl), a[1] + uy * (t + dl))
        seg(d, p, q, color, w)
        t += dl + gl

def dotted(d, a, b, color, r=4.5, step=16):
    L = math.dist(a, b)
    n = max(1, round(L / step))
    for i in range(n + 1):
        x = a[0] + (b[0] - a[0]) * i / n
        y = a[1] + (b[1] - a[1]) * i / n
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=color)

def faces(y):
    lv, tv, rv, bv = (CX - W, y), (CX, y - H), (CX + W, y), (CX, y + H)
    return lv, tv, rv, bv, (CX - W, y + T), (CX, y + H + T), (CX + W, y + T)

def apply_logo(bg=None):
    im = Image.new("RGBA", (N, N), rgba(bg) if bg else (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    line = rgba("#F3ECFF")
    d.line(sc((BX, YS[0]), (BX, YS[-1])), fill=line, width=12 * S)
    for y in YS:
        d.line(sc((BX, y), (CX - W, y)), fill=line, width=12 * S)
    tops = [("#D2B6FF", "#A273F5"), ("#B994FF", "#8D57EC"), ("#A57AF8", "#7841D6")]
    for i in reversed(range(3)):
        y = YS[i]
        lv, tv, rv, bv, lb, bb, rb = faces(y)
        fill(im, sc(lv, bv, bb, lb), "#6C39BF", "#4F2696", y - 2, y + H + T)
        fill(im, sc(bv, rv, rb, bb), "#4E2591", "#38196E", y - 2, y + H + T)
        top = sc(lv, tv, rv, bv)
        fill(im, top, tops[i][0], tops[i][1], y - H, y + H)
        sheen(im, top, y)
        d = ImageDraw.Draw(im)
        seg(d, lv, tv, rgba("#FFFFFF", 150), 2.5)
        seg(d, lv, bv, rgba("#E9DDFF", 110), 2)
        seg(d, bv, rv, rgba("#E9DDFF", 70), 2)
    for y in YS:
        r = 24
        d.ellipse([(BX - r) * S, (y - r) * S, (BX + r) * S, (y + r) * S], fill=line)
        r2 = 9
        d.ellipse([(BX - r2) * S, (y - r2) * S, (BX + r2) * S, (y + r2) * S], fill=rgba("#8D57EC"))
    return im.resize((512, 512), Image.LANCZOS)

def plan_logo(bg=None):
    im = Image.new("RGBA", (N, N), rgba(bg) if bg else (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    blue, pale = rgba("#7DD3FC"), rgba("#BAE6FD")
    d.line(sc((BX, YS[0]), (BX, YS[-1])), fill=blue, width=12 * S)
    for y in YS:
        dotted(d, (BX + 30, y), (CX - W - 2, y), blue)
    for i in reversed(range(3)):
        y = YS[i]
        lv, tv, rv, bv, lb, bb, rb = faces(y)
        fill(im, sc(lv, bv, bb, lb), "#0F2A3C", "#0B2030", y - 2, y + H + T)
        fill(im, sc(bv, rv, rb, bb), "#0B2130", "#081925", y - 2, y + H + T)
        top = sc(lv, tv, rv, bv)
        fill(im, top, "#1A4561", "#10304A", y - H, y + H)
        sheen(im, top, y, 0.12)
        d = ImageDraw.Draw(im)
        for a, b in ((lv, tv), (tv, rv)):
            dashed(d, a, b, pale, 6.5)
        for a, b in ((lv, bv), (bv, rv)):
            dashed(d, a, b, pale, 6.5)
        for a, b in ((lv, lb), (lb, bb), (bb, rb), (rb, rv), (bv, bb)):
            dashed(d, a, b, blue, 6.5, dash=9, gap=8)
    for y in YS:
        r, r2 = 24, 13
        d.ellipse([(BX - r) * S, (y - r) * S, (BX + r) * S, (y + r) * S], fill=blue)
        d.ellipse([(BX - r2) * S, (y - r2) * S, (BX + r2) * S, (y + r2) * S], fill=rgba(bg or "#0A1822"))
    return im.resize((512, 512), Image.LANCZOS)

out = os.path.dirname(os.path.abspath(__file__))
apply_logo().save(os.path.join(out, "app-repos-apply.png"))
plan_logo().save(os.path.join(out, "app-repos-plan.png"))
