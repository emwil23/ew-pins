"""Keepsake Journal 2027 Pinterest pins: real cover and pages placed on the blank Flow scenes. Run: python make_pins.py"""
import numpy as np, cv2, pymupdf
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path('E:/Pins/Keepsake_2027'); OUT = ROOT / 'Pins'; SITE = Path('D:/Code/digital-products/site/public')
FONTS = Path('E:/media/keepsake-ads/src')
W, H = 1000, 1778
U = 1536 / 470  # rough coordinates below were read off a 470 px wide overview
INK, WINE, GREY, CREAM = (40, 30, 28), (122, 31, 43), (78, 67, 62), (250, 245, 236)
NAMEFONT = {'Classic': ('fraunces-latin-wght-normal', 600, 4.4), 'Elegant': ('cormorant-garamond-latin-wght-normal', 600, 4.9),
            'Bold': ('playfair-display-latin-wght-normal', 600, 4.4), 'Hand': ('caveat-latin-wght-normal', 500, 5.2),
            'Script': ('great-vibes-latin-400-normal', None, 5.0)}
COVERS = {1: ('cover-1-kirie-frame', .5, .8205, '#F6EFE3', 'ms'), 2: ('cover-2-washi-pomegranate', .106, .888, '#7E1A26', 'ls'),
          3: ('cover-3-red-sun', .5, .855, '#F6EFE3', 'ms')}
# Demo PDF pages (0-based): 3 year, 4 intentions, 5 adventures, 6 birthdays, 7 month, 8-10 weeks, 14 memories, 85 review, 86 top 10, 87 letter

def cover(n, name, style):
    f, x, y, col, anchor = COVERS[n]
    im = Image.open(SITE / f'img/keepsake/{f}.webp').convert('RGB').resize((1360, 1760), Image.LANCZOS)
    file, wt, pct = NAMEFONT[style]
    ft = ImageFont.truetype(str(SITE / f'fonts/{file}.woff2'), round(1360 * pct / 100))
    if wt:
        axes = ft.get_variation_axes(); v = [a['default'] for a in axes]
        v[[i for i, a in enumerate(axes) if b'eight' in a['name']][0]] = wt
        ft.set_variation_by_axes(v)
    ImageDraw.Draw(im).text((1360 * x, 1760 * y), name, font=ft, fill=col, anchor=anchor)
    return np.array(im, np.float32)

DOC = pymupdf.open(ROOT / 'final/preview_US_Letter_demo.pdf')

def page(i):
    p = DOC[i].get_pixmap(dpi=150); a = np.frombuffer(p.samples, np.uint8).reshape(p.height, p.width, 3)
    a = np.clip(a / np.percentile(a, 90, axis=(0, 1)), 0, 1)
    return a.astype(np.float32) ** 1.5 * 255  # ink slightly heavier so it survives on a phone

def find(base, box):
    """Four corners of the blank cover near a rough box."""
    x0, y0, x1, y1 = [round(v * U) for v in box]
    m = 45; X0, Y0 = max(0, x0 - m), max(0, y0 - m); sub = base[Y0:y1 + m, X0:x1 + m].astype(np.uint8)
    gc = np.full(sub.shape[:2], cv2.GC_PR_BGD, np.uint8)
    gc[:12] = gc[-12:] = cv2.GC_BGD; gc[:, :12] = gc[:, -12:] = cv2.GC_BGD
    gc[m - 4:-(m - 4), m - 4:-(m - 4)] = cv2.GC_PR_FGD; gc[m + 30:-(m + 30), m + 30:-(m + 30)] = cv2.GC_FGD
    cv2.grabCut(sub[..., ::-1].copy(), gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    fg = cv2.morphologyEx(((gc == 1) | (gc == 3)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((25, 25)))
    h, w = fg.shape
    def line(idx, val):  # robust line through the outermost cover pixel of each row or column
        c = np.polyfit(idx, val, 1)
        for _ in range(6):
            r = np.abs(val - np.polyval(c, idx)); k = r <= max(2, np.percentile(r, 60)); c = np.polyfit(idx[k], val[k], 1)
        return c
    rows = np.arange(m + h // 8, h - m - h // 8); cols = np.arange(m + w // 8, w - m - w // 8)
    L = line(rows, np.array([fg[r].argmax() for r in rows])); R = line(rows, np.array([w - 1 - fg[r][::-1].argmax() for r in rows]))
    T = line(cols, np.array([fg[:, c].argmax() for c in cols])); B = line(cols, np.array([h - 1 - fg[:, c][::-1].argmax() for c in cols]))
    def meet(v, hz):
        y = (hz[0] * v[1] + hz[1]) / (1 - hz[0] * v[0]); return [v[0] * y + v[1] + X0, y + Y0]
    return np.float32([meet(L, T), meet(R, T), meet(R, B), meet(L, B)])

def poly(q, shape):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(q * 16))], 255, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m.astype(np.float32) / 255, (3, 3), 0)

def put_cover(base, art, q, skin=False, crop_sides=False):
    h, w = art.shape[:2]
    if crop_sides:  # A5 is narrower than the Letter art: trim the sides like the product page does (only cover 3 has no art near its sides)
        k = round((w - h * np.hypot(*(q[1] - q[0])) / np.hypot(*(q[3] - q[0]))) / 2)
        if k > 0: art = art[:, k:w - k]; w = art.shape[1]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    warped = cv2.warpPerspective(cv2.GaussianBlur(art, (0, 0), .8), M, base.shape[1::-1], flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = poly(q, base.shape)
    if skin:  # thumbs resting on the cover stay on top
        k = ((base[..., 0] > 105) & (base[..., 1] > 60)).astype(np.uint8)
        k = cv2.dilate(cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((9, 9))), np.ones((7, 7)))
        m = m * (1 - cv2.GaussianBlur(k.astype(np.float32), (0, 0), 2))
    lum = base.mean(2); ref = np.percentile(lum[m > .99], 60)
    shade = (np.clip(lum / ref, .45, 1.25) ** .8)[..., None]
    m = m[..., None]
    return base * (1 - m) + np.clip(warped * shade, 0, 255) * m

def put_page(base, art, x0, y0, x1, y1):
    """Multiply page ink onto a flat blank page, keeping the art's own proportions."""
    x0, y0, x1, y1 = [v * U for v in (x0, y0, x1, y1)]
    h, w = art.shape[:2]; s = min((x1 - x0) * .97 / w, (y1 - y0) * .96 / h)
    nw, nh = round(w * s), round(h * s); a = cv2.resize(art, (nw, nh), interpolation=cv2.INTER_AREA)
    X, Y = round((x0 + x1 - nw) / 2), round(y0 + (y1 - y0 - nh) * .45)
    roi = base[Y:Y + nh, X:X + nw]
    obj = (((roi.max(2) - roi.min(2)) > 48) | (roi.mean(2) < 90)).astype(np.uint8)  # pen, thumbs: ink goes under them
    obj = cv2.dilate(cv2.morphologyEx(obj, cv2.MORPH_OPEN, np.ones((5, 5))), np.ones((7, 7))).astype(np.float32)
    k = cv2.GaussianBlur(obj, (0, 0), 2)[..., None]
    base[Y:Y + nh, X:X + nw] = roi * (a / 255 * (1 - k) + k)
    return base

def fnt(name, size, wt):
    f = ImageFont.truetype(str(FONTS / f'{name}.ttf'), size)
    f.set_variation_by_axes([min(max(size, 9), 144), wt, 0, 0] if name == 'Fraunces' else [wt]); return f

def wrap(d, s, f, width):
    out = ['']
    for w in s.split():
        t = (out[-1] + ' ' + w).strip()
        if d.textlength(t, f) <= width: out[-1] = t
        else: out.append(w)
    return out

def frame(a, box):
    if box is None:  # drop the bottom strip that holds the generator mark, mirror calm texture on top
        a = a[:2420]; e = round(1536 * H / W) - 2420; a = np.concatenate([a[:e][::-1], a])
    else:
        x, y, w = box; h = round(w * H / W)
        assert y + h <= 2420 or x + w <= 1230, 'generator mark inside crop'
        a = a[y:y + h, x:x + w]
    return np.array(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)

def compose(im, p):
    dark = p.get('dark'); y_end = p.get('wash', 780); k = .62 if dark else .88
    t = np.clip((y_end - np.arange(H)) / 260, 0, 1); t = (t * t * (3 - 2 * t) * k)[:, None, None]
    a = im * (1 - t) + np.array((26, 16, 12) if dark else CREAM, np.float32) * t
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    h1, h2, sub, easy, inside = p['t']
    c1, c2, c3 = ((255, 250, 242), (245, 205, 170), (240, 230, 218)) if dark else (INK, WINE, GREY)
    big = 92
    while max(d.textlength(h1, fnt('Fraunces', big, 600)), d.textlength(h2, fnt('Fraunces', big, 400))) > 860: big -= 1
    assert big >= 58, (h1, big)
    y = 96
    d.text((W / 2, y), 'EW STUDIO', font=fnt('Figtree', 30, 600), fill=c2, anchor='ma'); y += 62
    d.text((W / 2, y), h1, font=fnt('Fraunces', big, 600), fill=c1, anchor='ma'); y += round(big * 1.2)
    d.text((W / 2, y), h2, font=fnt('Fraunces', big, 400), fill=c2, anchor='ma'); y += round(big * 1.2) + 26
    fs = fnt('Figtree', 40, 500)
    for s in wrap(d, sub, fs, 800): d.text((W / 2, y), s, font=fs, fill=c3, anchor='ma'); y += 54
    assert y < y_end - 60, (h1, y, y_end)
    if p.get('zoom'):  # readable close-up of a real page
        i, zx, zy, zw, zh = p['zoom']; cw, ch = 840, round(840 * zh / zw)
        px = DOC[i].get_pixmap(dpi=300, clip=pymupdf.Rect(zx, zy, zx + zw, zy + zh))
        c = Image.frombytes('RGB', (px.width, px.height), px.samples).resize((cw, ch), Image.LANCZOS).point(lambda v: round(255 * (v / 255) ** 1.5))
        m = Image.new('L', (cw * 2, ch * 2)); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw * 2 - 1, ch * 2 - 1), 44, fill=255); m = m.resize((cw, ch))
        x, y0 = (W - cw) // 2, y + 22
        sh = np.zeros((H, W), np.float32); sh[y0 + 8:y0 + ch + 8, x:x + cw] = 1; sh = (cv2.GaussianBlur(sh, (0, 0), 14) * .38)[..., None]
        im = Image.fromarray((np.array(im, np.float32) * (1 - sh)).astype(np.uint8)); im.paste(c, (x, y0), m); d = ImageDraw.Draw(im)
    fe, fi = fnt('Figtree', 40, 700), fnt('Figtree', 31, 500)
    while d.textlength(easy, fe) > 800: fe = fnt('Figtree', fe.size - 1, 700)
    while d.textlength(inside, fi) > 800: fi = fnt('Figtree', fi.size - 1, 500)
    pw = max(d.textlength(easy, fe), d.textlength(inside, fi)) + 90; ph = 138
    py = p.get('pill', 1580); x0 = (W - pw) / 2
    d.rounded_rectangle((x0, py, x0 + pw, py + ph), 34, fill=(255, 252, 246))
    d.text((W / 2, py + 26), easy, font=fe, fill=WINE, anchor='ma')
    d.text((W / 2, py + 84), inside, font=fi, fill=GREY, anchor='ma')
    if p.get('pages') and p.get('filled', 1):
        d.text((W / 2, py + ph + 12), 'Pages shown filled in as an example', font=fnt('Figtree', 24, 500), fill=(255, 250, 242),
               anchor='ma', stroke_width=3, stroke_fill=(60, 44, 36))
    return im

HARD = 'Printed hardcover · A5, A4 or US Letter'
INS = '53 weekly pages · 12 calendars · 12 memories pages'
PINS = [
 dict(n='gift', box=(60, 520, 1160), wash=720, c=[((97, 417, 285, 686), 1, 'Eleanor Hayes', 'Script')],
      t=('She has everything.', 'Except her year in a book.', 'Her name on the cover, and a place to keep every month of her 2027.', 'Type her name, pick 1 of 6 styles', HARD)),
 dict(n='week', zoom=(9, 45, 179, 523, 109), dark=1, pages=(9, 10), r=(47, 338, 237, 428, 619),
      t=('Where did the week go?', 'Keep one line a day.', 'A page for every week of 2027, so the small moments stay with you.', 'Five minutes each Sunday is enough', INS)),
 dict(n='memories', zoom=(14, 45, 336, 523, 128), pages=(7, 14), r=(50, 300, 240, 423, 582),
      t=('Photos lost on your phone?', 'Give them a page.', 'Two photos, a song, a meal and your best day, every month. A year you can hold.', 'The prompts are printed. Just fill in.', INS)),
 dict(n='birthdays', zoom=(6, 45, 53, 523, 123), pages=(6, 7), r=(45, 312, 237, 428, 600),
      t=('Forgot a birthday again?', 'Keep them on one page.', 'Every birthday and special day in one place, so you show up for your people.', 'Copy your dates in once and you are set', INS)),
 dict(n='tote', box=(260, 731, 950), wash=800, c=[((157, 457, 294, 650), 2, 'Nora Bell', 'Elegant')],
      t=('Good days slip by?', 'Carry a page for them.', 'An A5 hardcover that goes where you go. Waiting rooms turn into written memories.', 'Pick A5, add your name, done', 'A5 is 5.8 x 8.3 in · easy to carry')),
 dict(n='adventures', zoom=(5, 45, 53, 523, 139), pages=(3, 5), r=(50, 287, 238, 425, 557),
      t=('Every year feels the same?', '27 little adventures.', 'Small or big. Tick them off and look back on a 2027 you actually lived.', 'Write your first 3 tonight', INS)),
 dict(n='redsun', box=(0, 470, 1200), wash=720, pill=562, quad=[(154, 1364), (994, 1364), (994, 2536), (154, 2537)], c=[((47, 418, 264, 777), 3, 'Maya Rivera', 'Script')],
      t=('Bored of plain notebooks?', 'Put your name on 2027.', 'A cover so pretty you reach for it, and keep it for years.', 'Type your name, pick 1 of 6 styles', HARD)),
 dict(n='sunday', pill=1598, zoom=(8, 45, 648, 523, 88), pages=(8, 9), r=(47, 376, 237, 426, 656),
      t=('Quit every planner?', 'Try five minutes on Sunday.', 'One short line a day. By December your whole year is written.', 'Open this week and write one line', INS)),
 dict(n='top10', zoom=(85, 45, 53, 523, 133), dark=1, pages=(85, 86), filled=0, r=(50, 296, 235, 424, 578),
      t=('Last March is a blur?', 'End 2027 with your top 10.', 'Year in Review pages turn twelve busy months into a story you can tell.', 'Answer one question at a time', 'Year in Review · Top 10 moments · 12 memories pages')),
 dict(n='sisters', c=[((34, 283, 226, 571), 1, 'Anna Cole', 'Classic'), ((243, 283, 436, 571), 2, 'Claire Cole', 'Hand')],
      t=('Two sisters, one gift idea?', 'A book for each name.', 'Two covers, two stories, and a whole 2027 to compare later.', 'Pick two covers, type two names', HARD)),
 dict(n='letter', zoom=(87, 45, 53, 523, 123), dark=1, pages=(4, 87), r=(48, 281, 238, 428, 571),
      t=('Goals forgotten by spring?', 'Write to the you of 2028.', 'Set your word for the year now. Read your own letter when it ends.', 'Start with two words: Dear me', 'Intentions · Letter to future me · 12 memories pages')),
 dict(n='prompts', zoom=(4, 45, 53, 523, 139), pages=(4, 5), r=(47, 281, 237, 426, 562),
      t=('Staring at a blank page?', 'Every page asks you.', 'Your word, your hopes, moments to make. Go from stuck to started.', 'First pages take about ten minutes', INS)),
 dict(n='calm', zoom=(8, 45, 45, 539, 123), pages=(7, 8), r=(40, 276, 240, 437, 562),
      t=('Cluttered planner stress?', 'Quiet pages for 2027.', 'Airy white pages and soft painted fruit, so planning your week feels calm.', 'Open to this week and write one line', 'Weeks start Sunday · US holidays marked')),
 dict(n='grandma', c=[((127, 300, 344, 632), 1, 'Rose Miller', 'Bold')], skin=1, quad=[(411, 977), (1128, 977), (1127, 2067), (413, 2064)],
      t=("Grandma's stories, unwritten?", 'Give them a book.', 'Her days in her own handwriting, kept for the whole family to read.', 'Add her name. She just fills it in.', HARD)),
 dict(n='covers', dark=1, pill=1590, c=[((20, 321, 156, 524), 1, 'Maya Rivera', 'Script'), ((168, 320, 303, 523), 2, 'Nora Bell', 'Elegant'), ((314, 321, 451, 524), 3, 'Grace Lee', 'Classic')],
      t=('No journal feels like you?', 'Make this one yours.', '3 covers, 6 name styles, 3 sizes. A 2027 you will want to keep.', 'Pick a cover, type your name, done', HARD)),
]

if __name__ == '__main__':
    done = []
    for i, p in enumerate(PINS, 1):
        a = np.array(Image.open(ROOT / f'flow_raw/pins/scene-{i:02}.png').convert('RGB'), np.float32)
        for box, n, name, style in p.get('c', []):
            q = np.float32(p['quad']) if 'quad' in p else find(a, box); a = put_cover(a, cover(n, name, style), q, p.get('skin'), n == 3)
        if p.get('pages'):
            x0, y0, g, x1, y1 = p['r']
            a = put_page(a, page(p['pages'][0]), x0, y0, g, y1); a = put_page(a, page(p['pages'][1]), g, y0, x1, y1)
        im = compose(frame(a, p.get('box')), p); assert im.size == (W, H)
        im.save(OUT / f'kj-day{i:02}-{p["n"]}.jpg', quality=90); done.append(im)
    sh = Image.new('RGB', (5 * 420 + 20, 3 * 750 + 20), (60, 55, 52)); d = ImageDraw.Draw(sh)
    for k, im in enumerate(done):
        x, y = 20 + k % 5 * 420, 20 + k // 5 * 750; sh.paste(im.resize((400, 711), Image.LANCZOS), (x, y))
        d.text((x, y + 713), f'Dec {k + 1}', font=fnt('Figtree', 22, 600), fill=(240, 235, 228))
    sh.save(OUT / 'contact_sheet.jpg', quality=90)
