# Six 15 s problem reels: 3 Keepsake + 3 Budget Reset (Dec 15, 2026)

Format (same look as the first two ads): straight-down tabletop on a cream gingham cloth, one woman's hands, no face, warm window light. The problem comes in the first 3 s, the product answers it, and the shot ends on a still hero hold.
Video: Google Flow, Omni 1.2, 15 s each, 9:16, 720p, 1 output each, no retries (Emmanuel chose full 15 s Omni, Dec 15).
Sound: no voice. Soothing original music bed (ElevenLabs Music) plus Omni's quiet page and pencil sounds. The story is carried by on-screen cards (6 words max, burned in locally) and an end card that says "Link in bio".
Hooks were scored with `hookscore.py`. Rules: no price, no fake numbers or scarcity, and no Christmas delivery line (it expired Dec 15).

## Scripts

| Reel | Problem | Hook (score) | Cards 0-3 / 3-7 / 7-11 / 11-13 | End card 13-15 |
|---|---|---|---|---|
| K1 camera roll | Thousands of photos, no story | "Stop letting your camera roll keep 2026." (81) | Camera roll isn't a memory / Photos keep the moment / This keeps the story / A Memories page every month | The Keepsake Journal 2027 · Link in bio |
| K2 quit by February | Blank journals get abandoned | "Stop buying journals you quit by February." (87) | Quit journals by February? / Blank pages are the problem / Every week is already dated / One page a week. That's it. | The Keepsake Journal 2027 · Link in bio |
| K3 gift for mom | Another forgettable gift | "Stop giving mom things. Give her 2027." (83) | Stop giving mom things / Give her 2027 instead / Her name on the cover / A year she'll keep | Gift for mom · Link in bio |
| B1 paycheck by the 10th | Money gone, no idea where | "Stop letting your paycheck vanish by the 10th." (81) | Paycheck gone by the 10th? / It's not you. It's no plan. / Plan all 12 months / Every dollar gets a job | 2027 Budget Reset · Link in bio |
| B2 Christmas on the card | January credit card bill | "Stop paying for Christmas until March." (95) | Stop paying for Christmas until March / Try a no-spend January / Circle every $0 day / Watch the circles add up | 2027 Budget Reset · Link in bio |
| B3 savings never stick | Willpower runs out | "Stop saving with willpower. Color a box." (80) | Saving with willpower? Color a box. / Every save gets a box / Watch the page fill up / 52 weeks. 100 envelopes. $1,000. | 2027 Budget Reset · Link in bio |

## Paste into Flow

```
Model: Omni 1.2 (video)
Aspect ratio: 9:16 vertical
Length: 15 seconds
Outputs: exactly 1 per video, no variations, no retries
Quality: 720p

1. Name: k1_camera_roll       Kind: video  References: K_cover, K_memories_spread
2. Name: k2_quit_by_february  Kind: video  References: K_cover, K_week_spread
3. Name: k3_gift_for_mom      Kind: video  References: K_cover, K_top10_letter_spread
4. Name: b1_paycheck_10th     Kind: video  References: B_12_month_goal, B_1000_savings
5. Name: b2_christmas_card    Kind: video  References: B_no_spend_month
6. Name: b3_willpower         Kind: video  References: B_52_week, B_100_envelopes, B_1000_savings
```

### Shared set (prepended to every prompt)

```
Vertical 9:16 overhead product video, 15 seconds, filmed straight down from directly above (top-down flat lay), like a real phone video from a small stationery shop. Set: a cream and soft beige gingham tablecloth, warm natural window light from the left, soft real shadows. Hands: one woman's hands, light-medium skin, short nude nail polish, one thin gold ring, cream knit sweater cuffs. Her face never appears. Camera: locked-off overhead with a slight natural handheld feel, sharp focus, true-to-life color. Audio: room sound only (paper, pen or pencil, objects on the table). No voice, no speech, no music. Avoid: any on-screen text, subtitles, captions, logos or watermarks; a face; extra hands; warped or melting pages. Keep every product exactly as its reference image and never invent, change or add printed text, letters or numbers.
```

### 1. k1_camera_roll

```
[Shared set]. Props at the frame edges: a white mug of tea, a round cork coaster, a sprig of pine.
The journal is the burgundy hardcover in <K_cover>. Its inside pages look exactly like <K_memories_spread>.
0-3 s: Close top-down shot of a smartphone held in her right hand. She scrolls quickly with her thumb through an endless grid of small, colorful family photo thumbnails (blurry, no text, no faces readable).
3-7 s: She sighs, sets the phone face down at the edge of the frame, and slides the closed journal from <K_cover> into the center with her other hand.
7-11 s: She opens it flat to the spread in <K_memories_spread> and presses a small printed square photo (a soft, blurry beach snapshot) onto the right-hand page, smoothing it with two fingers.
11-15 s: Her hands lift out of frame. Hold still on the open spread with the photo, centered, for the last 3 seconds.
```

### 2. k2_quit_by_february

```
[Shared set]. Props at the frame edges: a white mug of tea, a round cork coaster, a few colored paper clips.
The journal is the burgundy hardcover in <K_cover>. Its inside pages look exactly like <K_week_spread>.
0-3 s: Three plain, unbranded notebooks in pastel pink, blue and sage lie stacked in the center. Her hand flips the top one open: the first page has a few lines of handwriting, then every page after it is blank. She flips the blank pages quickly.
3-7 s: She closes it and pushes the whole stack out of frame to the left, then slides the closed journal from <K_cover> into the center and taps the cover once.
7-11 s: She opens it flat to the weekly spread in <K_week_spread> and writes one short line in the first box with a black fine-liner pen. The handwriting is small and can't be read.
11-15 s: She puts the pen down across the bottom of the pages and her hands leave the frame. Hold still on the open weekly spread for the last 3 seconds.
```

### 3. k3_gift_for_mom

```
[Shared set]. Props at the frame edges: a small sprig of pine, a spool of thin burgundy satin ribbon, a blank cream gift tag.
The journal is the burgundy hardcover in <K_cover>. Its inside pages look exactly like <K_top10_letter_spread>.
0-3 s: In the center sit a plain white scented candle in a glass jar and a plain white mug, both unbranded. Her hand slowly pushes them both out of frame to the right.
3-7 s: Both hands bring the closed journal from <K_cover> into the center. She opens it briefly to the spread in <K_top10_letter_spread>, then closes it again.
7-11 s: She wraps the thin burgundy satin ribbon once around the closed journal and ties a neat small bow on the left side, then lays the blank cream gift tag on top, near the bow.
11-15 s: Her hands leave the frame. Hold still on the wrapped journal, cover fully visible and centered, for the last 3 seconds.
```

### 4. b1_paycheck_10th

```
[Shared set]. Props at the frame edges: a white mug of coffee, a small white calculator, a glass jar of colored pencils.
The printed US Letter pages look exactly like <B_12_month_goal> and <B_1000_savings>.
0-3 s: Her hand drops a loose pile of crumpled, blank white store receipts onto the center of the table (the receipts have no readable print). Next to them a phone lies face up with a dark, blank screen.
3-7 s: She sweeps the receipts aside into one small pile with the side of her hand and turns the phone face down.
7-11 s: She lays the page from <B_12_month_goal> in the center, then sets the page from <B_1000_savings> beside it, slightly overlapping, and places a sage-green colored pencil on top. Keep the camera high enough that both whole pages are in view.
11-15 s: Her hands leave the frame. Hold still on the two pages and the pencil for the last 3 seconds.
```

### 5. b2_christmas_card

```
[Shared set]. Props at the frame edges: scraps of red and gold Christmas wrapping paper, a loose red ribbon, a small pine sprig, a white mug of coffee.
The printed US Letter page looks exactly like <B_no_spend_month>.
0-3 s: A plain white envelope with no writing lies in the center. Her hand slides a folded white sheet out of it, opens it halfway, and pauses. The sheet has no readable print.
3-7 s: She folds the sheet back up, tucks it under the envelope, and sweeps the wrapping paper scraps and ribbon toward the top edge of the frame.
7-11 s: She lays the page from <B_no_spend_month> in the center and, with a sage-green colored pencil, colors in the small circle in one day box, then the next day's circle.
11-15 s: She sets the pencil down beside the page and her hands leave the frame. Hold still on the page for the last 3 seconds.
```

### 6. b3_willpower

```
[Shared set]. Props at the frame edges: a white mug of coffee, a round cork coaster, a small pad of pink sticky notes.
The printed US Letter pages look exactly like <B_52_week>, <B_100_envelopes> and <B_1000_savings>.
0-3 s: An almost empty clear glass jar stands in the center with a few coins at the bottom. Her hand drops in two more coins, then slides the jar to the top edge of the frame.
3-7 s: She lays the page from <B_100_envelopes> in the center and colors in one numbered box with a sage-green colored pencil. Two boxes are already colored.
7-11 s: She slides the pages from <B_52_week> and <B_1000_savings> in on either side so the three pages sit side by side, slightly overlapping, all fully in view.
11-15 s: She lays the pencil across the middle page and her hands leave the frame. Hold still on the three pages for the last 3 seconds.
```

## Edit (local, no credits)

Crop out the Gemini mark (top-anchored 632x1124, scaled to 1080x1920), burn in the cards above, add the end card from 13 s, and lay the music bed under Omni's room sound. If Omni garbles a page title, a caption card covers it, the same fix the first Budget ad used.
