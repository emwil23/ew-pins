"""Edit the six 15 s Omni problem reels: crop the Gemini mark, burn in cards, end card, music bed.

Usage: python3 build_problem_reels.py RAW_DIR MUSIC_MP3 OUT_DIR
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAW, MUSIC, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
SERIF = os.path.join(HERE, "..", "..", "keepsake-split", "fonts", "fraunces-latin-600-normal.woff2")
SANS = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
W, H, FPS, TOTAL = 1080, 1920, 24, 15.0
BURG, GREEN, INK = (138, 30, 46), (46, 75, 58), (42, 34, 48)
CREAM = (250, 246, 239)

K_END = ("The Keepsake Journal 2027", "Your name on the cover · Link in bio")
B_END = ("The 2027 Budget Reset", "Savings pages, sheet and app · Link in bio")
REELS = {
    "k1_camera_roll": (BURG, ["Camera roll isn't a memory", "Photos keep the moment", "This keeps the story",
                              "A Memories page every month"], K_END),
    "k2_quit_by_february": (BURG, ["Quit journals by February?", "Blank pages are the problem",
                                   "Every week is already dated", "One page a week. That's it."], K_END),
    "k3_gift_for_mom": (BURG, ["Stop giving mom things", "Give her 2027 instead", "Her name on the cover",
                               "A year she'll keep"], ("Gift for mom", "The Keepsake Journal 2027 · Link in bio")),
    "b1_paycheck_10th": (GREEN, ["Paycheck gone by the 10th?", "It's not you. It's no plan.", "Plan all 12 months",
                                 "Every dollar gets a job"], B_END),
    "b2_christmas_card": (GREEN, ["Still paying for Christmas?", "Try a no-spend January", "Circle every $0 day",
                                  "Watch the circles add up"], B_END),
    "b3_willpower": (GREEN, ["Saving on willpower? Color a box.", "Every save gets a box", "Watch the page fill up",
                             "52 weeks. 100 envelopes. $1,000."], B_END),
}
SLOTS = [(0.0, 3.0), (3.0, 7.0), (7.0, 11.0), (11.0, 13.0)]


def fit(path, txt, size, maxw):
    while ImageFont.truetype(path, size).getlength(txt) > maxw:
        size -= 2
    return ImageFont.truetype(path, size)


def card(img, txt, y, accent, serif):
    f = fit(SERIF if serif else SANS, txt, 66 if serif else 58, 780)
    tw = f.getlength(txt)
    cx = W / 2 - 40  # keep clear of the right-side app buttons
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - tw / 2 - 44, y - 68, cx + tw / 2 + 44, y + 68), radius=36, fill=CREAM + (242,))
    d.text((cx, y), txt, font=f, fill=accent, anchor="mm")


def end_card(img, t, accent, title, sub):
    a = min(1.0, (t - 13.0) / 0.35)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle((100, 1150, 940, 1420), radius=36, fill=CREAM + (int(242 * a),))
    d.text((520, 1240), title, font=fit(SERIF, title, 62, 760), fill=accent + (int(255 * a),), anchor="mm")
    d.text((520, 1340), sub, font=fit(SANS, sub, 42, 780), fill=INK + (int(255 * a),), anchor="mm")
    img.alpha_composite(ov)


def build(name, accent, cards, end):
    src = os.path.join(RAW, name + ".mp4")
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-vf",
                          "crop=632:1124:44:0,scale=1080:1920:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    n_src = len(raw) // (W * H * 3)
    out = os.path.join(OUT, name + "_15s.mp4")
    af = (f"[1:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume=0.85,afade=t=in:d=0.3,afade=t=out:st={TOTAL-1.2}:d=1.2[m];"
          f"[2:a]volume=0.15,apad,atrim=0:{TOTAL}[r];[m][r]amix=inputs=2:normalize=0,atrim=0:{TOTAL}[aout]")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", MUSIC, "-i", src, "-filter_complex", af, "-map", "0:v", "-map", "[aout]",
           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
           "-t", str(TOTAL), "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)):
        t = i / FPS
        k = min(i, n_src - 1)
        img = Image.fromarray(np.frombuffer(raw, np.uint8, W * H * 3, k * W * H * 3).reshape(H, W, 3)).convert("RGBA")
        for j, (s, e) in enumerate(SLOTS):
            if s <= t < e:
                if j == 0:
                    card(img, cards[0], 330, accent, serif=True)  # hook up top, frame 1
                else:
                    card(img, cards[j], 1330, accent, serif=False)
        if t >= 13.0:
            end_card(img, t, accent, *end)
        p.stdin.write(np.asarray(img.convert("RGB")).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, (accent, cards, end) in REELS.items():
        print(build(name, accent, cards, end))
