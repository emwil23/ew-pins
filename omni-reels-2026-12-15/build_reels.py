"""Build the two 9:16 reel ads (Keepsake, Budget Reset) from the Omni 1.2 clips.

Usage: python3 build_reels.py RAW_DIR VO_DIR PAGES_DIR OUT_DIR [--preview]
  RAW_DIR   folder with keepsake_reel_omni12.mp4, budget_reel_omni12.mp4
  VO_DIR    folder with k_vo.mp3, b_vo.mp3 (Eryn, ElevenLabs)
  PAGES_DIR folder with page2/3/5/6.png (sample PDF pages at 150 dpi) and page4.png ($1,000 page)

Edit choices:
- Crop x=44, y=0, 632x1124 of the 720x1280 clip (hides the Gemini mark bottom right), scale to 1080x1920.
- Voice is split per sentence and placed on the picture beats.
- Budget: 2.6-7.6 s are real page close-ups (Omni garbled the page text there), and a caption card
  covers the garbled headings on the fanned pages in the last shot.
"""
import subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAW, VO, PAGES, OUT = sys.argv[1:5]
MUSIC = sys.argv[5] if len(sys.argv) > 5 else None  # music-only mode: no voice, captions stay on screen
FPS = 24
W, H = 1080, 1920
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "keepsake-split", "fonts")
SANS = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SERIF = os.path.join(FONT_DIR, "fraunces-latin-600-normal.woff2")


def font(path, size):
    return ImageFont.truetype(path, size)


def read_frames(path):
    """Return the clip as a list of 1080x1920 cropped uint8 frames."""
    cmd = ["ffmpeg", "-loglevel", "error", "-i", path, "-vf",
           "crop=632:1124:44:0,scale=1080:1920:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    return [np.frombuffer(raw, np.uint8, W * H * 3, i * W * H * 3).reshape(H, W, 3) for i in range(n)]


# ---------- text helpers ----------
def outlined(draw, xy, text, fnt, fill=(255, 255, 255), stroke=(30, 24, 34), sw=7, anchor="mm"):
    draw.text(xy, text, font=fnt, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)


def pill(img, box, text, fnt, bg, fg, radius=40):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=radius, fill=bg)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    d.text((cx, cy), text, font=fnt, fill=fg, anchor="mm")


def draw_subs(img, t, subs):
    d = ImageDraw.Draw(img)
    for s, e, txt in subs:
        if s <= t < e:
            size = 64
            while font(SANS, size).getlength(txt) > 860:
                size -= 2
            outlined(d, (W / 2 - 40, 1330), txt, font(SANS, size))


def draw_card(img, t, cards, fnt, bg, fg, y=330):
    for s, e, txt in cards:
        if s <= t < e:
            tw = fnt.getlength(txt)
            x0 = (W / 2 - 40) - (tw + 88) / 2
            pill(img, (x0, y - 70, x0 + tw + 88, y + 70), txt, fnt, bg, fg)


def end_card(img, t, start, title, sub, accent, ink):
    if t < start:
        return
    a = min(1.0, (t - start) / 0.35)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    box = (110, 1160, 970, 1430)
    d.rounded_rectangle(box, radius=36, fill=(250, 246, 239, int(240 * a)))
    d.text((540, 1245), title, font=font(SERIF, 62), fill=accent + (int(255 * a),), anchor="mm")
    d.text((540, 1345), sub, font=font(SANS, 46), fill=ink + (int(255 * a),), anchor="mm")
    img.alpha_composite(ov)


def encode(frames_fn, n, audio_filter, inputs, out):
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    for i in inputs:
        cmd += ["-i", i]
    cmd += ["-filter_complex", audio_filter, "-map", "0:v", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium",
            "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frames_fn(i).tobytes())
    p.stdin.close()
    p.wait()
    assert p.returncode == 0


def music_mix(total, room_vol=0.15):
    """Input 1 = music bed, input 2 = Omni room sound."""
    return (f"[1:a]atrim=0:{total},asetpts=PTS-STARTPTS,volume=0.85,afade=t=in:d=0.3,afade=t=out:st={total-0.8}:d=0.8[m];"
            f"[2:a]volume={room_vol},apad,atrim=0:{total}[room];[m][room]amix=inputs=2:normalize=0,atrim=0:{total}[aout]")


def vo_mix(segments, total, room_vol=0.18):
    """segments: (src_start, src_end, place_at) of the VO (input 1); room sound = input 2."""
    parts, labels = [], []
    for k, (s, e, at) in enumerate(segments):
        ms = int(at * 1000)
        parts.append(f"[1:a]atrim={s}:{e},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[v{k}]")
        labels.append(f"[v{k}]")
    parts.append(f"[2:a]volume={room_vol},apad,atrim=0:{total}[room]")
    labels.append("[room]")
    parts.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,atrim=0:{total},afade=t=out:st={total-0.4}:d=0.4[aout]")
    return ";".join(parts)


# ---------- KEEPSAKE ----------
def build_keepsake():
    frames = read_frames(os.path.join(RAW, "keepsake_reel_omni12.mp4"))
    total = 14.5
    n = int(total * FPS)
    burg, ink, cream = (138, 30, 46), (42, 34, 48), (250, 246, 239)
    # VO sentence segments (src start, src end, place at)
    seg = [(0.0, 3.24, 0.3), (3.24, 5.9, 3.8), (5.9, 7.86, 6.9), (7.86, 10.95, 9.4)]
    off = {0: 0.3, 1: 3.8 - 3.24, 2: 6.9 - 5.9, 3: 9.4 - 7.86}
    subs_src = [  # (start, end, text, segment)
        (0.0, 1.96, "Stop letting 2027", 0), (1.96, 3.24, "disappear like 2026 did.", 0),
        (3.24, 4.15, "Never finish a journal?", 1), (4.15, 5.9, "One page a week, already dated.", 1),
        (5.9, 7.86, "A Memories page each month.", 2),
        (7.86, 8.86, "Your name on the cover.", 3), (8.86, 10.95, "Your 2027, kept.", 3),
    ]
    subs = [(s + off[g], e + off[g], txt) for s, e, txt, g in subs_src]
    cards = [(0.0, 3.4, "Don't lose 2027 too")]
    cfont = font(SERIF, 64)

    def frame(i):
        t = i / FPS
        src = frames[min(i, len(frames) - 1)]
        img = Image.fromarray(src).convert("RGBA")
        draw_card(img, t, cards, cfont, cream + (240,), burg)
        if t < 12.3:
            draw_subs(img, t, subs)
        end_card(img, t, 12.3, "The Keepsake Journal 2027", "Your name on the cover · Link in bio", burg, ink)
        return np.asarray(img.convert("RGB"))

    if MUSIC:
        encode(frame, n, music_mix(total), [MUSIC, os.path.join(RAW, "keepsake_reel_omni12.mp4")],
               os.path.join(OUT, "keepsake_reel_ad_9x16_music.mp4"))
        return
    encode(frame, n, vo_mix(seg, total), [os.path.join(VO, "k_vo.mp3"), os.path.join(RAW, "keepsake_reel_omni12.mp4")],
           os.path.join(OUT, "keepsake_reel_ad_9x16.mp4"))


# ---------- BUDGET ----------
SAGE = (126, 160, 132)


def page_img(name, crop):
    im = Image.open(os.path.join(PAGES, name)).convert("RGB").crop(crop)
    return im


def closeup(page, t, dur, zoom=(1.0, 1.07), bg=(248, 247, 242)):
    """Full-frame close-up of a real page with a slow push in."""
    canvas = Image.new("RGB", (W, H), bg)
    z = zoom[0] + (zoom[1] - zoom[0]) * min(1, t / dur)
    pw = int(W * 0.98 * z)
    ph = int(page.height * pw / page.width)
    p = page.resize((pw, ph), Image.LANCZOS)
    canvas.paste(p, ((W - pw) // 2, (H - ph) // 2 - 60))
    return canvas


def build_budget():
    frames = read_frames(os.path.join(RAW, "budget_reel_omni12.mp4"))
    total = 14.0
    n = int(total * FPS)
    green, ink, cream = (46, 75, 58), (42, 34, 48), (248, 247, 242)
    # $1,000 page: circles centers in the 150 dpi page (full page 1275x1650)
    p4 = Image.open(os.path.join(PAGES, "page4.png")).convert("RGB")
    crop4 = (60, 40, 1215, 1420)
    fills = []
    for k in range(14):
        r, c = divmod(k, 10)
        fills.append((178 + 102 * c - crop4[0], 362 + 103 * r - crop4[1]))
    p4c = p4.crop(crop4)
    montage = [page_img(f"page{n_}.png", (60, 40, 1215, 1500)) for n_ in (2, 3, 5, 6)]

    A_end, B_end, C_end = 2.6, 5.0, 7.6
    D_src0 = 7.8  # Omni time used from C_end on

    def fill_page(t):
        im = p4c.copy()
        d = ImageDraw.Draw(im, "RGBA")
        done = 3 + int(t / 0.2)  # 3 already colored, then one every 0.2 s
        for k, (cx, cy) in enumerate(fills[:min(done, len(fills))]):
            d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=SAGE + (150,))
        return im

    seg = [(0.0, 1.87, 0.2), (1.87, 4.17, 2.7), (4.17, 6.86, 5.1), (6.86, 8.52, 7.9), (8.52, 11.1, 9.9)]
    off = {0: 0.2, 1: 2.7 - 1.87, 2: 5.1 - 4.17, 3: 7.9 - 6.86, 4: 9.9 - 8.52}
    subs_src = [
        (0.0, 1.87, "Stop budgeting in your head.", 0),
        (1.87, 4.17, "Hate budgeting? Save $10, color one in.", 1),
        (4.17, 5.55, "12 savings challenges.", 2), (5.55, 6.86, "A spreadsheet. An app.", 2),
        (6.86, 8.52, "All dated for 2027.", 3),
        (8.52, 11.1, "One box at a time.", 4),
    ]
    subs = [(s + off[g], e + off[g], txt) for s, e, txt, g in subs_src]
    cards = [(0.0, 2.6, "Color a box instead")]
    cfont = font(SERIF, 64)
    hfont = font(SANS, 60)

    def frame(i):
        t = i / FPS
        if t < A_end:
            img = Image.fromarray(frames[i]).convert("RGBA")
        elif t < B_end:
            tt = t - A_end
            img = closeup(fill_page(tt), tt, B_end - A_end).convert("RGBA")
        elif t < C_end:
            tt = t - B_end
            k = min(3, int(tt / ((C_end - B_end) / 4)))
            img = closeup(montage[k], tt % ((C_end - B_end) / 4), (C_end - B_end) / 4, zoom=(1.03, 1.0)).convert("RGBA")
        else:
            si = int(round((D_src0 + (t - C_end)) * FPS))
            img = Image.fromarray(frames[min(si, len(frames) - 1)]).convert("RGBA")
            # card over the garbled headings of the fanned pages
            label = "All dated for 2027" if t < 9.9 else "One box at a time"
            pill(img, (360, 785, 1030, 980), label, hfont, (248, 247, 242, 245), green, radius=30)
        draw_card(img, t, cards, cfont, cream + (240,), green)
        if t < C_end:
            draw_subs(img, t, subs)
        end_card(img, t, 12.0, "The 2027 Budget Reset", "Savings pages, sheet and app · Link in bio", green, ink)
        return np.asarray(img.convert("RGB"))

    raw = os.path.join(RAW, "budget_reel_omni12.mp4")
    if MUSIC:
        af = (f"[2:a]atrim=0:{A_end},asetpts=PTS-STARTPTS,volume=0.15[r1];"
              f"[2:a]atrim={D_src0},asetpts=PTS-STARTPTS,volume=0.15,adelay={int(C_end*1000)}|{int(C_end*1000)}[r2];"
              f"[1:a]atrim=0:{total},asetpts=PTS-STARTPTS,volume=0.85,afade=t=in:d=0.3,afade=t=out:st={total-0.8}:d=0.8[m];"
              f"[m][r1][r2]amix=inputs=3:normalize=0,atrim=0:{total}[aout]")
        encode(frame, n, af, [MUSIC, raw], os.path.join(OUT, "budget_reset_reel_ad_9x16_music.mp4"))
        return
    # room sound: Omni audio for 0-2.6 and from 7.6 (Omni 7.8+); silent during the real-page close-ups
    raw = os.path.join(RAW, "budget_reel_omni12.mp4")
    af = vo_mix(seg, total, room_vol=0.0)
    room = (f"[2:a]atrim=0:{A_end},asetpts=PTS-STARTPTS,volume=0.18,afade=t=out:st={A_end-0.2}:d=0.2[r1];"
            f"[2:a]atrim={D_src0},asetpts=PTS-STARTPTS,volume=0.18,afade=t=in:d=0.2,adelay={int(C_end*1000)}|{int(C_end*1000)}[r2];")
    af = room + af.replace("[aout]", "[vo]")
    af += ";[vo][r1][r2]amix=inputs=3:normalize=0,atrim=0:" + str(total) + "[aout]"
    encode(frame, n, af, [os.path.join(VO, "b_vo.mp3"), raw], os.path.join(OUT, "budget_reset_reel_ad_9x16.mp4"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_keepsake()
    build_budget()
