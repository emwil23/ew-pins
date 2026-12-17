# Keepsake 3 Reels: detailed Flow prompts for a real-phone look (v2, Dec 17, 2026)

This replaces the short prompts in `KEEPSAKE_3_REELS_SCRIPTS.md`. The hooks, cards and captions there stay the same, except for the R3 cards, which change (see the R3 note below).

## How the shots are split (my choice, and why)

AI video gives itself away in three places: long takes with many actions, hard physics (scissors cutting, a fast flip through 12 pages, objects appearing), and camera moves. So each Reel is built like a real phone edit: **two plain overhead takes with one cut**. Each take has only 2 or 3 simple hand actions at normal human speed.

| Reel | Take A | Take B | Total |
|---|---|---|---|
| R1 camera roll | 7 s: book set down, cover opened | 8 s: thumb riffles the pages, stops on a Memories page, hold | 15 s |
| R2 real life vs pages | Bottom half: 7.5 s write a line + 7.5 s tape a photo. Top half: 2 life clips, 7.5 s each (or your own phone clips, better) | | 15 s |
| R3 ticket stub | 10 s: stub hovers over the wastebasket, set down, book opened | 10 s: stub taped on, one line written, hold | 20 s |

**Continuity rule.** Take B must start on exactly the frame Take A ends on. In Flow, make Take B with **Extend** (or "frames to video") from Take A's last frame. If that isn't available, attach a screenshot of Take A's last frame as Take B's first reference. Same set, same props in the same places, same light, same sleeves.

**Changes from v1:**
- R3 drops the scissors. Blades cutting paper is where AI fails most. New R3 cards: "Stop throwing away your ticket stubs." / "Keep them here." / "Tape it." / "One line about the night." / end card. The R3 caption still says "Trim it" and needs that sentence removed.
- R1 uses a thumb riffle with natural motion blur instead of a clean page-by-page flip.

**Cover name.** The cover reference says "Your Name Here", and that reads as fake on video. Best fix: use a cover reference with a real name (for example a "kept by Emma" version from the product photos on your PC). Second-best: every prompt keeps her left hand resting over the name line whenever the cover is in view.

**AI label.** Even when it looks real, keep the "Made with AI" label on the post (Meta can detect and label it anyway).

---

## REALISM BLOCK (paste at the top of every Omni prompt)

```
REAL SMARTPHONE FOOTAGE, NOT CGI. Shot on an iPhone main camera (26 mm equivalent, f/1.8), 1080x1920 vertical, 30 frames per second, shutter 1/60 s, so fast hand movements show light natural motion blur. Phone held by hand roughly 45 cm straight above the table, pointing straight down: a top-down flat lay. Tiny natural handheld sway of 1 to 2 millimetres, like breathing, and nothing else: no zoom, no pan, no tilt, no dolly, no orbit, no cut inside this take. Autofocus stays on the book; a very slight focus breathe when a hand first enters the frame is fine.

LIGHT: one large window just out of frame on the left, soft overcast late-morning daylight, about 5000 K, slightly warm. Soft real shadows fall to the right of hands and objects, soft-edged, not black. Gentle highlight on the satin ribbon and the glossy photo paper. No studio light, no rim light, no glow, no haze, no lens flare, no colour grade. Natural phone colour: true whites, slightly warm, mild phone sharpening, very fine sensor noise in the shadows.

SURFACE: a cotton tablecloth with a small cream-and-beige gingham check (about 1 cm squares) and a visible woven texture, two soft natural wrinkles running diagonally, lying flat on a wooden table. Nothing else on the table unless this prompt lists it.

HANDS: one adult woman's hands only, light-medium skin, natural knuckle creases, faint veins on the back of the hand, slightly dry cuticles, short rounded nails with nude polish that is a little worn at the tips, one thin plain gold band on the right ring finger. Cream chunky-knit sweater sleeves pushed to mid-forearm, with loose yarn texture visible. Five fingers on each hand at all times. Movements are unhurried, at normal real-life speed, with small natural pauses and tiny corrections, never robotic or perfectly smooth. Her face and body never appear, only hands and forearms.

THE JOURNAL: an A5 hardcover (about 15 x 21 cm) exactly as in <K_cover>. Deep burgundy (wine red) cover with a fine linen-paper texture, a cream paper-cut border of vines, leaves, apples and cherries, cream printed title text. A burgundy satin ribbon bookmark. The cover and every page must look exactly like the reference images: never invent, change, add or move any printed text, letters, numbers or illustrations. Inside paper: warm ivory, uncoated, slightly thick, pages that curve gently up from the spine, a soft shadow in the gutter, the page edges a little uneven like a real bound book. The page count and thickness never change during the take.

PHYSICS: paper bends and casts its own small shadow when lifted; a page turns with a real arc and settles with a tiny bounce; objects keep the same size, shape and position unless a hand moves them; nothing appears, disappears or changes colour; no morphing.

AUDIO: real room sound only. Paper rustle, the soft thud of the book on cloth, a fine-liner pen scratching, quiet tape sounds, faint room tone. No music, no voice, no breathing, no speech.

AVOID: CGI, 3D render, plastic or waxy skin, over-smooth hands, extra or missing fingers, fused fingers, warped or melting pages, flickering text, gibberish letters, a face, a second person, slow motion, time-lapse, cinematic shallow depth of field, heavy bokeh, vignette, film grain overlay, watermarks, logos, captions, subtitles, on-screen text.
```

---

## R1 · "Your camera roll won't remember 2027" (15 s)

Cards are burned in locally: 0-2 s "Your camera roll won't remember 2027." · 2-4 s "This will." · 4-12 s "One memory. Every month." · 12-15 s "Keep 2027 · Link in bio".

### R1-A · 7 s · references: K_cover, K_memories_spread

```
[REALISM BLOCK]
PROPS (fixed for the whole take): top-left corner, a white ceramic mug of milky tea, half full, with a faint tea ring inside, on a round cork coaster. Bottom-right corner, three loose printed 4x4 inch photos lying slightly fanned, glossy, showing soft out-of-focus scenes (snowy street, birthday candles, beach), no readable faces. The middle of the frame starts empty: just the gingham cloth.

0.0-1.5 s: Her right hand enters from the bottom edge holding the closed journal from <K_cover> by its spine, about 5 cm above the cloth, and sets it down flat in the centre with a soft thud. The book lands slightly crooked, about 5 degrees clockwise. The cover faces up.
1.5-3.0 s: Her left hand comes in from the left and rests flat on the lower third of the cover, covering the "kept by" name line, and nudges the book straight. Her right thumb slides under the front edge of the cover.
3.0-5.5 s: Her right hand lifts the front cover and opens it in one natural arc to the left. The cover lands open on the cloth with a slight bounce, and the first ivory pages curve up from the spine. The burgundy ribbon is visible lying across the bottom.
5.5-7.0 s: Both hands rest lightly on the edges of the open book, holding it flat. Hold almost still; only the tiny handheld sway.
END FRAME (must match the start of R1-B): the book open flat in the centre on its first pages, left hand on the left page edge, right thumb resting on the right-hand page edges, ready to riffle.
```

### R1-B · 8 s · Extend from R1-A (or use R1-A's last frame) · references: K_memories_spread, K_week_spread

```
[REALISM BLOCK]
Same set, props and light as the previous take, continuing from its last frame: the journal from <K_cover> open flat in the centre, left hand on the left page edge, right thumb on the right-hand page edges.
0.0-4.5 s: Keeping the book flat, she bends the right-hand block of pages slightly upward with her thumb and lets them riffle off her thumb from right to left at a natural, medium speed, a few pages at a time. The pages fan and fall with natural motion blur, and you glimpse weekly pages like <K_week_spread> and monthly Memories pages like <K_memories_spread>, some with small printed photos taped into the dashed boxes. The riffle slows down at the end.
4.5-6.0 s: Her thumb stops the riffle and she presses the book open flat at a spread that looks exactly like <K_memories_spread>: the left page is the "27 adventures for 2027" list, the right page is "Memories of January" with the pomegranate illustration. One small glossy square photo of a snowy street is taped with a strip of clear tape into the left dashed box on the right-hand page. She smooths the gutter once with two fingers.
6.0-8.0 s: Both hands slide out of the frame to the bottom. Hold perfectly still on the open spread, centred, for the last 2 seconds; only the faint handheld sway and the light stay.
```

---

## R2 · "Last week in real life vs. on 2 pages" (15 s, split 50/50)

Build: the journal fills the bottom half and the life clips fill the top half, cropped and assembled locally. Cards sit on the split line: 0-3 s "Last week in real life vs. on 2 pages" · 3-6 s "Tuesday: rain, again" · 6-9 s "Sunday: pancakes, obviously" · 9-12 s "Same week. Kept forever." · 12-15 s "Keep your weeks · Link in bio".

**Top half, best option:** 2 to 4 of your own phone clips, vertical, 3 to 4 s each: rain on a window or a wet sidewalk, a coffee cup, pancakes, a sunset walk. Real footage on top makes the whole Reel read as real. If you don't have any, use R2-L1 and R2-L2 below.

### R2-B1 · 7.5 s (bottom, journal) · references: K_cover, K_week_spread

```
[REALISM BLOCK]
FRAMING: the open journal sits in the LOWER half of the vertical frame; the upper half shows only gingham cloth (it will be covered in the edit).
PROPS: right edge, a white mug of black coffee on a cork coaster; lower-left edge, a short roll of pale pink washi tape and a black fine-liner pen lying diagonally.
0.0-2.0 s: The journal from <K_cover> already lies open flat on the weekly spread exactly as in <K_week_spread> (left page: the "01 January" month calendar; right page: "Week 01" with the day boxes). Her right hand enters from the right and picks up the black fine-liner pen; she uncaps it with her thumb and lays the cap on the cloth.
2.0-6.0 s: She leans the side of her hand on the right-hand page and writes one short line on an empty dotted line under one of the day boxes, at normal writing speed with small natural pen lifts. The ink is black, the handwriting small and loose; from this distance the words cannot be read. Her left hand holds the left page flat.
6.0-7.5 s: She lifts the pen and rests it on the cloth next to the book. Both hands stay at the edges of the frame.
END FRAME: the book open on the same spread, pen lying on the right of the book, hands at the frame edges.
```

### R2-B2 · 7.5 s · Extend from R2-B1 · references: K_week_spread

```
[REALISM BLOCK]
Same framing, set and props, continuing from the previous take's last frame.
0.0-2.0 s: Her right hand picks up a small square glossy printed photo (about 5 x 5 cm, a soft-focus top-down picture of a stack of pancakes with berries) from just below the book and turns it face up.
2.0-4.5 s: She places it inside the dashed "photo or ticket" box at the bottom right of the right-hand page, slightly crooked, then tears a short strip of pale pink washi tape from the roll with her fingers (a small natural tear, slightly jagged end) and lays it across the top edge of the photo.
4.5-6.0 s: She presses the tape down with her thumb and runs her palm once across the right-hand page.
6.0-7.5 s: Hands slide out at the bottom. Hold still on the finished spread.
```

### R2-L1 · 7.5 s (top half fallback, no references)

```
[REALISM BLOCK, but replace the camera, surface, hands and journal sections with this:] Handheld iPhone video, vertical, eye level, filmed through a window from inside a warm kitchen: rain running down the glass in real droplets and streaks; outside, slightly out of focus, a wet suburban sidewalk with a parked car and a person in a yellow raincoat walking a child with a small umbrella away from camera (backs only, no faces). Grey daylight, a little condensation on the lower corner of the glass. Natural handheld micro-movement, autofocus on the droplets. Sound: rain on glass. No text.
```

### R2-L2 · 7.5 s (top half fallback, no references)

```
[REALISM BLOCK, but replace the camera, surface, hands and journal sections with this:] Handheld iPhone video, vertical, top-down over a wooden kitchen table on a slow Sunday morning: a white plate with a stack of four slightly uneven homemade pancakes, butter melting on top. A hand drizzles maple syrup slowly from a small glass jug; the syrup runs down the sides naturally. Warm window light from the left, a crumpled linen napkin and a fork at the edge. Sound: kitchen room tone, the faint clink of the jug. No text.
```

---

## R3 · "Stop throwing away your ticket stubs" (20 s)

Cards: 0-2 s "Stop throwing away your ticket stubs." · 2-5 s "Keep them here." · 10-14 s "Tape it." · 14-17 s "One line about the night." · 17-20 s "Keep every stub · Link in bio". The 5-10 s gap has no card, so the opening of the book carries it.

### R3-A · 10 s · references: K_cover, K_memories_spread

```
[REALISM BLOCK]
PROPS (fixed): top-left edge, a small round woven seagrass wastebasket seen from above, partly in frame, with a crumpled receipt inside. Right edge, a roll of pale pink washi tape and a black fine-liner pen. Centre-left, the closed journal from <K_cover> lying flat, slightly crooked.
THE TICKET STUB: one used cinema ticket stub, thin cream card stock about 5 x 7 cm, printed in faded red and black ink with blurred, unreadable small print, one short edge torn and slightly fuzzy, a soft fold crease across the middle so it doesn't lie perfectly flat.
0.0-2.0 s: Already moving at frame one: her right hand holds the ticket stub between thumb and index finger, about 10 cm above the opening of the wastebasket, and lowers it as if to drop it in.
2.0-3.5 s: She pauses, then pulls the stub back out over the table.
3.5-5.0 s: She lays the stub on the cloth beside the journal; it settles slightly curled along its fold.
5.0-8.5 s: Her left hand rests on the lower third of the cover (covering the name line) while her right hand opens the front cover and then turns a thick section of pages at once, opening the book flat at a spread that looks exactly like <K_memories_spread> ("Memories of January" on the right).
8.5-10.0 s: Both hands press the book flat at its edges. Hold.
END FRAME: book open flat on the Memories spread in the centre, the ticket stub lying on the cloth just right of the book, hands at the book edges.
```

### R3-B · 10 s · Extend from R3-A · references: K_memories_spread

```
[REALISM BLOCK]
Continue from the previous take's last frame: same set, props, stub and spread.
0.0-2.5 s: Her right hand picks up the ticket stub and places it inside the empty right-hand dashed "photo or ticket" box on the "Memories of January" page, slightly angled. Its fold makes one corner lift a few millimetres.
2.5-5.0 s: She pulls a short strip of pale pink washi tape off the roll with a quiet tearing sound and lays it diagonally across the stub's top-left corner, then a second small strip across the bottom-right corner. She presses each strip down with her thumb; the stub now lies flat.
5.0-8.0 s: She picks up the black fine-liner, uncaps it, and writes one short line on the dotted line just under the stub at normal speed. Small loose handwriting that cannot be read from this distance.
8.0-10.0 s: She caps the pen, lays it down, and both hands slide out of the bottom of the frame. Hold perfectly still on the spread with the taped stub, centred.
```

---

## Paste into Flow Agent mode (one batch)

```
Model: Omni 1.2 (video)
Aspect ratio: 9:16 vertical
Outputs: exactly 1 per video, no variations, no retries
Quality: 720p (use 1080p if offered at the same cost)
For every item: put the REALISM BLOCK at the start of the prompt.
Items marked "Extend" are made from the last frame of the item named.

1. r1a_book_open        video  7 s    refs: K_cover, K_memories_spread
2. r1b_riffle_hold      video  8 s    Extend from r1a_book_open   refs: K_memories_spread, K_week_spread
3. r2b1_write_line      video  7.5 s  refs: K_cover, K_week_spread
4. r2b2_tape_photo      video  7.5 s  Extend from r2b1_write_line   refs: K_week_spread
5. r2l1_rain_window     video  7.5 s  no refs (skip if you use your own phone clips)
6. r2l2_pancakes        video  7.5 s  no refs (skip if you use your own phone clips)
7. r3a_stub_save        video  10 s   refs: K_cover, K_memories_spread
8. r3b_tape_write       video  10 s   Extend from r3a_stub_save   refs: K_memories_spread
```
References are in `ads/omni-reels-2026-12-15/problem-reels/refs/` (K_cover.png, K_memories_spread.png, K_week_spread.png). If Flow only offers fixed lengths (8 or 10 s), generate at that length and I'll trim each take to the timings above.

## After Flow
Send the clips back the usual way (an ew-pins branch or the PC folder). I'll then join each A/B pair on the cut, add the cards, the music bed and a slight zoom to hide the Gemini mark, and check the realism frame by frame (hands, text, page count) before anything is queued.
