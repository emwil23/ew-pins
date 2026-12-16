"""Build 6 IG/FB carousels (1080x1350): 3 Keepsake + 3 Budget (spreadsheet + app).

Backgrounds: Google Flow lifestyle photos in flow_raw/<name>.png (Nano Banana 3 batch, FLOW_BATCH.md).
Product truth: real cover/page/screen images in refs/ overlaid as cards where the slide says so.
If a Flow image is missing, a flat placeholder is used and the slide is marked PLACEHOLDER.

Run: python3 build_v2.py  ->  out/<carousel>/<carousel>_NN.jpg + out/sheet_<carousel>.jpg
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS, REFS, FLOW, STK = (os.path.join(HERE, d) for d in ("fonts", "refs", "flow_raw", "stickers"))
OUT = os.path.join(HERE, "out")
W, H = 1080, 1350
HANDLE = "@ewstudioz"
MISSING = []

KEEP = dict(paper=(247, 240, 231), ink=(42, 26, 28), accent=(100, 18, 30), soft=(236, 222, 205), grey=(122, 106, 104))
BUDGET = dict(paper=(250, 246, 243), ink=(42, 34, 48), accent=(176, 92, 92), soft=(244, 226, 222), grey=(120, 112, 124),
              deep=(58, 46, 66))


# ---------- fonts ----------
def serif(size, w=600):
    f = ImageFont.truetype(os.path.join(FONTS, "fraunces.woff2"), size)
    names = [a["name"].decode() for a in f.get_variation_axes()]
    vals = {a["name"].decode(): a["default"] for a in f.get_variation_axes()}
    vals.update({"Optical Size": min(max(size, 9), 144), "Weight": w})
    f.set_variation_by_axes([vals[n] for n in names])
    return f


def italic(size):
    f = ImageFont.truetype(os.path.join(FONTS, "fraunces_it.woff2"), size)
    f.set_variation_by_axes([min(max(size, 9), 144)])
    return f


def sans(size, w=500):
    f = ImageFont.truetype(os.path.join(FONTS, "figtree.woff2"), size)
    f.set_variation_by_axes([w])
    return f


# ---------- image helpers ----------
def cover_crop(im, w, h, fy=0.5, fx=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = round((im.width - w) * fx)
    y = round((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def flow(name, th, fy=0.5):
    p = os.path.join(FLOW, name + ".png")
    if os.path.exists(p):
        im = remove_mark(Image.open(p).convert("RGB"))
        return cover_crop(im, W, H, fy=fy)
    MISSING.append(name)
    img = Image.new("RGB", (W, H), th["soft"])
    ImageDraw.Draw(img).text((W / 2, H / 2), f"PLACEHOLDER {name}", font=sans(36, 700), fill=th["grey"], anchor="mm")
    return img


MARK_C = (1460, 2044)  # centre of Flow's sparkle on 1752x2336 Nano Banana 3 output
MARK_A = np.load(os.path.join(HERE, "flow_mark_alpha.npy"))  # its alpha, measured Dec 14


def remove_mark(img):
    """Undo Flow's semi-transparent white sparkle: original = (seen - a*255) / (1 - a), then soften the outline."""
    if img.size != (1752, 2336):
        return img
    a = np.asarray(img, np.float32).copy()
    R = MARK_A.shape[0] // 2
    cx, cy = MARK_C
    al = MARK_A[:, :, None]
    reg = a[cy - R:cy + R, cx - R:cx + R]
    a[cy - R:cy + R, cx - R:cx + R] = (reg - al * 255) / (1 - al)
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    box = (cx - R, cy - R, cx + R, cy + R)
    soft = np.asarray(out.crop(box).filter(ImageFilter.MedianFilter(9)), np.float32)
    shape = Image.fromarray(((MARK_A > MARK_A.max() * 0.3) * 255).astype(np.uint8))
    w = np.asarray(shape.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)), np.float32)[:, :, None] / 255
    reg = np.asarray(out.crop(box), np.float32)
    out.paste(Image.fromarray((reg * (1 - w) + soft * w).astype(np.uint8)), box[:2])
    return out


def ref(name):
    return Image.open(os.path.join(REFS, name + ".png")).convert("RGB")


def rounded(im, r=22):
    im = im.convert("RGBA")
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=r, fill=255)
    im.putalpha(m)
    return im


def shadowed(base, im, xy, blur=24, off=(0, 16), alpha=110, angle=0):
    im = im.convert("RGBA")
    if angle:
        im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    pad = blur * 3
    sh = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    mask = im.split()[3].point(lambda a: alpha if a > 8 else 0)
    sh.paste((0, 0, 0, 255), (pad, pad), mask)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    x, y = xy
    base.paste(sh, (x - pad + off[0], y - pad + off[1]), sh)
    base.paste(im, (x, y), im)


def fit(im, maxw, maxh):
    im = im.copy()
    r = min(maxw / im.width, maxh / im.height)
    return im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def balanced(d, text, font, maxw):
    lines = wrap(d, text, font, maxw)
    if len(lines) != 2:
        return lines
    words = text.split()
    best = min(range(1, len(words)), key=lambda i: max(d.textlength(" ".join(words[:i]), font=font),
                                                        d.textlength(" ".join(words[i:]), font=font)))
    return [" ".join(words[:best]), " ".join(words[best:])]


def fade_band(img, top, height, color, a0, a1):
    """Vertical paper fade: alpha a0 at `top` to a1 at top+height."""
    band = Image.new("RGBA", (W, height), color + (0,))
    grad = Image.linear_gradient("L").resize((W, height))
    grad = grad.point(lambda v: round(a0 + (a1 - a0) * v / 255))
    band.putalpha(grad)
    img.paste(band, (0, top), band)


# ---------- slide parts ----------
def chrome(img, th, n, total, light=False):
    d = ImageDraw.Draw(img)
    lum = sum(img.convert("L").crop((0, H - 110, W, H - 30)).resize((1, 1)).getpixel((0, 0)) for _ in [0])
    col = (255, 255, 255) if lum < 150 else th["ink"]
    top = (255, 255, 255) if img.convert("L").crop((W - 160, 40, W - 40, 110)).resize((1, 1)).getpixel((0, 0)) < 150 else th["ink"]
    d.text((W - 70, 70), f"{n}/{total}", font=sans(26, 650), fill=top, anchor="ra")
    d.text((70, H - 58), HANDLE, font=sans(24, 650), fill=col, anchor="ls")
    if n < total:
        d.text((W - 112, H - 58), "swipe", font=sans(24, 650), fill=col, anchor="rs")
        ay = H - 66
        for seg in ((W - 102, ay, W - 72, ay), (W - 82, ay - 8, W - 72, ay), (W - 82, ay + 8, W - 72, ay)):
            d.line(seg, fill=col, width=3)


def headline(d, y, kicker, l1, l2, th, size=78, maxw=920, ink=None, acc=None):
    if kicker:
        d.text((W / 2, y), kicker.upper(), font=sans(25, 750), fill=acc or th["accent"], anchor="ma")
        y += 52
    while max(d.textlength(l1, font=serif(size)), d.textlength(l2, font=italic(size)) if l2 else 0) > maxw:
        size -= 2
    d.text((W / 2, y), l1, font=serif(size), fill=ink or th["ink"], anchor="ma")
    y += size * 1.1
    if l2:
        d.text((W / 2, y), l2, font=italic(size), fill=acc or th["accent"], anchor="ma")
        y += size * 1.15
    return y


def body_box(img, th, text, y=None, size=33, maxw=860):
    d = ImageDraw.Draw(img)
    f = sans(size, 550)
    lines = wrap(d, text, f, maxw)
    lh = round(size * 1.38)
    bh = lh * len(lines) + 56
    bw = max(d.textlength(l, font=f) for l in lines) + 90
    y = y if y is not None else H - 120 - bh
    box = Image.new("RGBA", (round(bw), bh), th["paper"] + (238,))
    box = rounded(box, 28)
    x = round((W - bw) / 2)
    img.paste(box, (x, y), box)
    for i, l in enumerate(lines):
        d.text((W / 2, y + 28 + i * lh + lh / 2), l, font=f, fill=th["ink"], anchor="mm")
    return y


# ---------- slide types ----------
def photo_slide(th, n, total, bg, kicker, l1, l2=None, body=None, card=None, card_w=760, card_y=None, fy=0.5, size=74):
    img = flow(bg, th, fy=fy)
    fade_band(img, 0, 300, th["paper"], 246, 246)
    fade_band(img, 300, 170, th["paper"], 246, 0)
    d = ImageDraw.Draw(img)
    hy = headline(d, 128, kicker, l1, l2, th, size=size)
    if card:
        c = rounded(fit(ref(card), card_w, 600))
        cy = card_y if card_y is not None else round(hy + 60)
        shadowed(img, c, ((W - c.width) // 2, cy))
    if body:
        body_box(img, th, body)
    chrome(img, th, n, total, light=not body)
    return img


def text_slide(th, n, total, bg, kicker, l1, l2=None, lines=None, body=None, card=None, card_w=840, size=72):
    def draw(img, y0):
        d = ImageDraw.Draw(img)
        y = headline(d, y0, kicker, l1, l2, th, size=size) + 40
        if card:
            c = rounded(fit(ref(card), card_w, 640))
            shadowed(img, c, ((W - c.width) // 2, round(y)))
            y += c.height + 50
        if lines:
            f = sans(38, 600)
            lw = max(d.textlength(t, font=f) for t in lines) + 55
            x0 = round((W - lw) / 2)
            for t in lines:
                d.ellipse((x0, y + 10, x0 + 26, y + 36), fill=th["accent"])
                d.text((x0 + 55, y + 23), t, font=f, fill=th["ink"], anchor="lm")
                y += 82
        if body:
            f = sans(36, 550)
            for l in wrap(d, body, f, 820):
                d.text((W / 2, y), l, font=f, fill=th["ink"], anchor="ma")
                y += 52
        return y

    probe = Image.new("RGB", (W, H))
    h = draw(probe, 0)
    y0 = round((H - h) / 2) - 10
    img = flow(bg, th) if bg else Image.new("RGB", (W, H), th["paper"])
    if bg:
        panel = rounded(Image.new("RGBA", (940, round(h) + 120), th["paper"] + (238,)), 36)
        shadowed(img, panel, (70, y0 - 60), alpha=50)
    draw(img, y0)
    chrome(img, th, n, total)
    return img


def prompt_slide(th, n, total, bg, num, title, sub, sticker):
    img = flow(bg, th).filter(ImageFilter.GaussianBlur(14))
    d = ImageDraw.Draw(img)
    card = rounded(Image.new("RGBA", (880, 900), th["paper"] + (250,)), 36)
    shadowed(img, card, (100, 250), alpha=70)
    st = Image.open(os.path.join(STK, sticker + ".png")).convert("RGBA")
    st = fit(st, 340, 260)
    f, fi = serif(64, 600), italic(40)
    tl, sl = balanced(d, title, f, 720), balanced(d, sub, fi, 700)
    total_h = st.height + 40 + 80 + 76 * len(tl) + 24 + 52 * len(sl)
    y = 250 + (900 - total_h) // 2
    img.paste(st, ((W - st.width) // 2, y), st)
    y += st.height + 40
    d.text((W / 2, y), num, font=serif(54, 500), fill=th["accent"], anchor="ma")
    y += 80
    for l in tl:
        d.text((W / 2, y), l, font=f, fill=th["ink"], anchor="ma")
        y += 76
    y += 24
    for l in sl:
        d.text((W / 2, y), l, font=fi, fill=th["grey"], anchor="ma")
        y += 52
    chrome(img, th, n, total, light=True)
    return img


def cta_slide(th, n, total, kicker, l1, l2, small, product=None, products=None, items=None, bg_color=None):
    col = bg_color or th["accent"]
    img = Image.new("RGB", (W, H), col)
    d = ImageDraw.Draw(img)
    y = 120
    if product:
        p = fit(ref(product), 820, 470)
        p = rounded(p, 18)
        shadowed(img, p, ((W - p.width) // 2, y), alpha=140)
        y += p.height + 60
    if products:
        ims = [fit(ref(p), 270, 360) for p in products]
        x = (W - sum(i.width for i in ims) - 40 * (len(ims) - 1)) // 2
        for k, im in enumerate(ims):
            shadowed(img, rounded(im, 8), (x, y + (0 if k == 1 else 30)), alpha=140, angle=(-4, 0, 4)[k])
            x += im.width + 40
        y += 440
    d.text((W / 2, y), kicker.upper(), font=sans(27, 750), fill=th["soft"], anchor="ma")
    y += 56
    size = 74
    while max(d.textlength(l1, font=serif(size)), d.textlength(l2, font=italic(size))) > 940:
        size -= 2
    d.text((W / 2, y), l1, font=serif(size), fill=(255, 255, 255), anchor="ma")
    d.text((W / 2, y + size * 1.1), l2, font=italic(size), fill=th["soft"], anchor="ma")
    y += size * 2.6
    for t in items or []:
        d.text((W / 2, y), t, font=sans(34, 600), fill=(255, 255, 255), anchor="ma")
        y += 54
    d.text((W / 2, H - 150), small, font=sans(31, 700), fill=th["soft"], anchor="ma")
    chrome(img, th, n, total, light=True)
    return img


# ---------- the 6 carousels ----------
def k1(t, N=7):
    return [
        photo_slide(t, 1, N, "k01_hero_bed", "For moms who forget the little things", "Moms, keep 2027", "without a blank page.", size=80),
        photo_slide(t, 2, N, "k02_mom_kitchen_writing", "Why one line is enough", "You won’t remember", "the little things",
                    body="The first word, the snow day, the joke at dinner. One line a week keeps them."),
        photo_slide(t, 3, N, "k03_week_flatlay", "Every week", "Already dated.", "No blank page.",
                    body="All 53 weeks of 2027 are set up for you. Open it, write a line, close it."),
        photo_slide(t, 4, N, "k04_memories_polaroid", "Every month", "A Memories page", "for the best day",
                    body="Room for a photo or a ticket, the best day of the month, and a first."),
        photo_slide(t, 5, N, "k05_december_evening", "Every December", "Your top 10 moments", "and a letter to future you",
                    body="Write the letter in December 2027. It stays sealed until 01/01/2028."),
        photo_slide(t, 6, N, "k06_tote_shoulder", "Made for you", "Your name", "on the cover",
                    body="An A5 hardcover that fits in your bag. A lovely gift for mom, too."),
        cta_slide(t, 7, N, "The Keepsake Journal 2027", "Send this to a mom", "who says “I’ll write it down later.”",
                  "Your name on the cover  •  link in bio", products=["K_cover_washi_pomegranate", "K_cover_kirie_frame", "K_cover_red_sun"]),
    ]


def k2(t, N=6):
    return [
        photo_slide(t, 1, N, "k07_gift_unwrap", "A gift for her, 2027", "Pick her cover.", "Her name goes on it.", size=80),
        photo_slide(t, 2, N, "k08_kirie_couch_mom", "Cover 1 • Kirie Frame", "For the mom who", "keeps every card."),
        photo_slide(t, 3, N, "k09_washi_cafe", "Cover 2 • Washi Pomegranate", "For the friend who", "journals at the café."),
        photo_slide(t, 4, N, "k10_redsun_adventure", "Cover 3 • Red Sun", "For the sister who", "says yes to every trip."),
        photo_slide(t, 5, N, "k11_three_covers", "Same journal inside", "Three covers,", "one year to keep.",
                    body="53 dated weeks, a Memories page every month, her top 10 moments and a letter to future her."),
        cta_slide(t, 6, N, "The Keepsake Journal 2027", "Send this to the one", "you’d give it to.",
                  "Her name on the cover  •  link in bio", products=["K_cover_kirie_frame", "K_cover_washi_pomegranate", "K_cover_red_sun"]),
    ]


def k3(t, N=9):
    P = [("01", "The nickname they called you", "Kids, partners, friends. Write it the week it starts.", "el-pencil", "k02_mom_kitchen_writing"),
         ("02", "The meal everyone asked for twice", "And who was at the table.", "el-teacup", "k09_washi_cafe"),
         ("03", "The song you wore out", "Write the month you played it most.", "el-blossom", "k10_redsun_adventure"),
         ("04", "Who showed up when it mattered", "The call, the drop-off, the hug.", "el-envelope", "k08_kirie_couch_mom"),
         ("05", "The ticket from that one night", "Tape it in before it goes through the wash.", "el-ticket", "k12_ticket_taping"),
         ("06", "The small win nobody saw", "You’ll want proof you did it.", "el-pressed", "k03_week_flatlay"),
         ("07", "The best day of each month", "Twelve lines, and you have the whole year.", "el-polaroid", "k04_memories_polaroid")]
    s = [photo_slide(t, 1, N, "k12_ticket_taping", "Save this for 2027", "7 things you’ll forget", "unless you write them down.", size=76)]
    for i, (num, title, sub, st, bg) in enumerate(P, 2):
        s.append(prompt_slide(t, i, N, bg, num, title, sub, st))
    s.append(photo_slide(t, N, N, "k05_december_evening", "The Keepsake Journal 2027", "A page for", "every one of these.",
                         body="One line a week, a Memories page every month. Save this list for your first page. Link in bio."))
    return s


def b1(t, N=7):
    return [
        photo_slide(t, 1, N, "b01_desk_app_dashboard", "2027 budget app", "Your budget app shouldn’t", "cost $100 a year.", size=72),
        text_slide(t, 2, N, "b10_blush_surface", "Do the math", "Popular budget apps:", "about $100 a year.",
                   lines=["1 year: about $100", "3 years: about $300", "5 years: about $500"],
                   body="Ours is one payment. You keep it, with no subscription."),
        photo_slide(t, 3, N, "b04_dark_mode_night", "Private by design", "Yours to keep.", "Your numbers stay home.",
                    body="One file that opens in your browser and works offline. No account to make."),
        photo_slide(t, 4, N, "b06_bank_paste_flatlay", "Transactions", "Paste your bank statement.", "Done.",
                    body="Copy rows from your bank’s CSV, paste, and pick categories."),
        photo_slide(t, 5, N, "b05_couch_month_calendar", "Month view", "Every month, every bill,", "every day.",
                    body="Left to spend, planned vs actual, and a calendar of bills and paydays."),
        photo_slide(t, 6, N, "b08_sunday_reset_sofa", "Paycheck + debt payoff", "Every 2027 payday,", "already dated.",
                    body="Snowball vs avalanche, with your debt-free date and the interest you save."),
        cta_slide(t, 7, N, "The 2027 Budget App", "Pay once.", "Keep it.", "Share this with a friend who still pays monthly",
                  product="B_app_hero", items=["10 screens • works offline", "Mac, Windows and Chromebook browsers", "Light and dark mode"],
                  bg_color=t["deep"]),
    ]


def b2(t, N=7):
    return [
        photo_slide(t, 1, N, "b02_paystub_hands", "Paid every 2 weeks?", "Find your 3-paycheck", "months in 2027.", size=76),
        text_slide(t, 2, N, "b11_sage_surface", "Why it matters", "26 paydays a year", "= 2 months with 3.",
                   body="Most biweekly schedules get 26 paydays. Twelve months take 24, so two months get a third check. Plan it before it slips into everyday spending."),
        photo_slide(t, 3, N, "b03_counter_sheet", "Paycheck Budgeter", "Pick your pay schedule.", "See the 3-check months.",
                    body="Weekly, biweekly, semi-monthly or monthly. Every 2027 payday on the calendar."),
        photo_slide(t, 4, N, "b12_new_year_desk", "Annual dashboard", "Your whole year", "at a glance.",
                    body="6 numbers and 6 charts that fill in from your transactions."),
        photo_slide(t, 5, N, "b09_savings_jar", "Debt + savings", "Snowball or avalanche?", "See both.",
                    body="Up to 8 debts side by side, with your debt-free date and your savings goals."),
        text_slide(t, 6, N, "b10_blush_surface", "Excel + Google Sheets", "25 tabs that", "do the math for you.",
                   lines=["Formulas locked, nothing breaks", "3 themes: Blush, Sage and Dark", "A demo and a blank copy of each", "Pay once, no subscription"]),
        cta_slide(t, 7, N, "The 2027 Budget Spreadsheet", "Save this for your", "first paycheck of 2027.", "Link in bio",
                  product="B_sheet_hero", items=["Excel and Google Sheets", "Paycheck Budgeter + smart calendar", "Pay once, no subscription"],
                  bg_color=t["deep"]),
    ]


def b3(t, N=6):
    return [
        photo_slide(t, 1, N, "b07_two_laptops", "2027 budget", "Spreadsheet people", "vs app people.", size=80),
        photo_slide(t, 2, N, "b03_counter_sheet", "Spreadsheet people", "You want every tab.", None,
                    body="Excel or Google Sheets, formulas you can tweak, and a budget you can share with your partner."),
        photo_slide(t, 3, N, "b04_dark_mode_night", "App people", "You just want", "to open it and go.",
                    body="One file in your browser. Paste a bank statement in one step. Dark mode in a click."),
        text_slide(t, 4, N, "b11_sage_surface", "Side by side", "What each one does", None, card="B_bundle_which_one", card_w=820, size=64),
        text_slide(t, 5, N, "b10_blush_surface", "Either way", "Built for 2027.", "Pay once.",
                   lines=["Every 2027 payday, dated", "Debt snowball vs avalanche", "Savings goals and bills", "No subscription"]),
        cta_slide(t, 6, N, "Can’t pick? The 2027 Budget Reset has both", "Comment SHEET", "or APP.", "Link in bio",
                  product="B_app_hero", bg_color=t["deep"]),
    ]


SETS = {"k1_moms_one_line": (k1, KEEP), "k2_which_one_is_her": (k2, KEEP), "k3_seven_things": (k3, KEEP),
        "b1_app_no_subscription": (b1, BUDGET), "b2_three_paycheck_months": (b2, BUDGET), "b3_sheet_vs_app": (b3, BUDGET)}


def sheet(paths, out):
    tw, th_ = 270, 338
    rows = (len(paths) + 4) // 5
    s = Image.new("RGB", (5 * (tw + 10) + 10, rows * (th_ + 10) + 10), (215, 215, 215))
    for i, p in enumerate(paths):
        s.paste(Image.open(p).resize((tw, th_)), (10 + (i % 5) * (tw + 10), 10 + (i // 5) * (th_ + 10)))
    s.save(out, quality=88)


def main(only=None):
    for key, (fn, th) in SETS.items():
        if only and key not in only:
            continue
        folder = os.path.join(OUT, key)
        os.makedirs(folder, exist_ok=True)
        paths = []
        for i, im in enumerate(fn(th), 1):
            p = os.path.join(folder, f"{key}_{i:02}.jpg")
            im.convert("RGB").save(p, quality=92)
            paths.append(p)
        sheet(paths, os.path.join(OUT, f"sheet_{key}.jpg"))
    if MISSING:
        print("Placeholders used for:", sorted(set(MISSING)))


if __name__ == "__main__":
    main(sys.argv[1:] or None)
