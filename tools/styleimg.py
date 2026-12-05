"""Square, face-centred crop with a subtle Soundtrack Radio look:
warm red/orange glow at the bottom and a film-strip band along the bottom edge."""
from PIL import Image, ImageDraw, ImageFilter


def face_box(im):
    try:
        import cv2, numpy as np
        g = cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2GRAY)
        casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        s = max(1, max(g.shape) // 1200)
        small = cv2.resize(g, (g.shape[1] // s, g.shape[0] // s)) if s > 1 else g
        faces = casc.detectMultiScale(small, 1.1, 6, minSize=(max(30, min(small.shape) // 14),) * 2)
        if len(faces):
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            return x * s, y * s, w * s, h * s
    except Exception as e:
        print('face detection not available', e)
    return None


def square_crop(im, crop=None):
    w, h = im.size
    if crop:   # hand-checked crop: centre x, centre y (fractions of the picture), side (fraction of the shorter edge)
        cx, cy, frac = crop
        side = int(min(w, h) * frac)
        left = int(min(max(cx * w - side / 2, 0), w - side)); top = int(min(max(cy * h - side / 2, 0), h - side))
        return im.crop((left, top, left + side, top + side)), True, side
    f = face_box(im)
    if f:
        fx, fy, fw, fh = f
        side = min(w, h, int(max(fw, fh) * 3.2))
        cx, cy = fx + fw / 2, fy + fh * 0.75
        left = int(min(max(cx - side / 2, 0), w - side)); top = int(min(max(cy - side / 2, 0), h - side))
    else:
        side = min(w, h)
        left = (w - side) // 2
        top = int(min((h - side) * 0.15, h - side)) if h > w else 0
    return im.crop((left, top, left + side, top + side)), bool(f), side


def style(im, size=800, crop=None):
    im = im.convert('RGB')
    sq, found, side = square_crop(im, crop)
    sq = sq.resize((size, size), Image.LANCZOS)
    # warm brand glow at the bottom
    glow = Image.new('RGB', (size, size), (126, 20, 10))
    mask = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(mask)
    for y in range(size):
        t = max(0, (y - size * 0.55) / (size * 0.45))
        d.line([(0, y), (size, y)], fill=int(170 * t ** 1.6))
    sq = Image.composite(glow, sq, mask)
    # thin orange line + film strip band
    band = int(size * 0.07)
    d = ImageDraw.Draw(sq)
    d.rectangle([0, size - band, size, size], fill=(26, 8, 6))
    d.rectangle([0, size - band - 3, size, size - band], fill=(221, 98, 21))
    hole_w, hole_h = int(size * 0.028), int(band * 0.42)
    gap = int(size * 0.052)
    y0 = size - band + (band - hole_h) // 2
    x = gap // 2
    while x < size:
        d.rounded_rectangle([x, y0, x + hole_w, y0 + hole_h], radius=3, fill=(232, 222, 210))
        x += gap
    return sq, found, side
