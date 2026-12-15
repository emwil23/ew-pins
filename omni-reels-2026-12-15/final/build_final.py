"""Build the two 9:16 music-only reel ads from the raw Omni 1.2 takes.

Top-anchored 1.135 zoom removes the Gemini sparkle (bottom right, y~1135-1180 of 1280),
then cream text cards (Georgia Bold) and soothing original music (ElevenLabs Music, own account)
with the clip's room sound kept low underneath.
Run: python -I build_final.py   (from anywhere; paths are absolute)
"""
import subprocess, pathlib

D = pathlib.Path(r"E:\Pins\Ads\omni-reels-2026-12-15")
MUSIC = pathlib.Path(r"E:\media\ewillyz-keep\music\original")
FONT = "C\\:/Windows/Fonts/georgiab.ttf"
W, H = 1080, 1920
ZOOM = 1.135

ADS = {
    "keepsake": dict(
        src=D / "keepsake_reel_omni12.mp4",
        music=MUSIC / "keepsake-warm-acoustic-36s.mp3",
        y=250,  # over the mug/coaster, clear of the journal cover
        cards=[(0, 2.5, "Don't lose 2027 too"),
               (2.5, 6, "One page a week. Dated."),
               (6, 9, "A Memories page every month"),
               (9, 11.6, "Your name on the cover"),
               (11.6, 13.1, "The Keepsake Journal 2027\nLink in bio")]),
    "budget": dict(
        src=D / "budget_reel_omni12.mp4",
        music=MUSIC / "au-calm-piano-gayageum-36s.mp3",
        y=780,  # from 5.5 s the band sits over the AI-garbled page titles
        cards=[(0, 3, "Stop budgeting in your head"),
               (3, 5.5, "Save $10. Color one in."),
               (5.5, 8, "12 challenges + sheet + app"),
               (8, 10, "All dated for 2027"),
               (10, 12, "One box at a time"),
               (12, 13.1, "2027 Budget Reset\nLink in bio")],
        early_y=250),  # first two cards stay high so the coloring is seen
}


def card_filters(ad, tmp):
    f = []
    for i, (a, b, text) in enumerate(ad["cards"]):
        y = ad.get("early_y", ad["y"]) if a < 5.5 else ad["y"]
        lines = text.count("\n") + 1
        h = 70 * lines + 70
        tf = tmp / f"card{i}.txt"
        tf.write_text(text, encoding="utf-8", newline="")  # no CRLF: drawtext shows \r as a blank line
        en = f"enable='gte(t,{a})*lt(t,{b})'"  # half-open, so two cards never overlap
        f.append(f"drawbox=x=60:y={y}:w=960:h={h}:color=0xFFF8EC@0.94:t=fill:{en}")
        f.append(f"drawtext=fontfile='{FONT}':textfile='{tf.as_posix().replace(':', chr(92) + ':')}'"
                 f":fontsize=58:fontcolor=0x3B2A22:line_spacing=14:text_align=center"
                 f":x=(w-text_w)/2:y={y}+({h}-text_h)/2:{en}")
    return f


def build(name, ad):
    tmp = D / f"_cards_{name}"
    tmp.mkdir(exist_ok=True)
    cw, ch = round(720 / ZOOM) // 2 * 2, round(1280 / ZOOM) // 2 * 2
    v = [f"crop={cw}:{ch}:(iw-{cw})/2:0", f"scale={W}:{H}:flags=lanczos", "setsar=1"] + card_filters(ad, tmp)
    fc = (f"[0:v]{','.join(v)}[v];"
          f"[0:a]volume=0.3[room];[1:a]atrim=0:13.03,afade=t=in:d=0.4,afade=t=out:st=11.5:d=1.5,volume=0.9[mus];"
          f"[room][mus]amix=inputs=2:normalize=0[a]")
    out = D / f"{name}_reel_final.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ad["src"]), "-i", str(ad["music"]),
                    "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", "13.03",
                    "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(out)


for n, a in ADS.items():
    build(n, a)

