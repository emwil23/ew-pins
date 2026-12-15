# Two vertical ads for Instagram Reels + YouTube Shorts (Dec 15, 2026)

Products: The Keepsake Journal 2027, and the 2027 Budget Reset Bundle.
Video: Google Flow, **Omni 1.2**, one take each, 13 s clips (96 credits total, Emmanuel approved Dec 15).
Reference reel: @awkwerrrrd, instagram.com/p/Dfb1p2XAX9K (frames + notes: ew-pins branch `claude/project-thread-84vakx`, folder `ig-ref-Dfb1p2XAX9K/`).

## What we took from the reference reel (format only, not the video)

- Shot straight down on a yellow gingham tablecloth, warm window light, with a cork coaster, mug, wicker basket and pink sticky notes at the edges.
- Real hands handle the product. No face. The picture changes every 2 to 4 s: a wide overhead shot, then a close shot of one page.
- The best beat is the buyer's objection, answered by one real page ("Planner? You've never used one." / "True, but this one's undated"). We use that same move in beat 2 of each ad.
- What we fixed: their opening is a greeting ("Hi, I'm..."), the video is 2 minutes long and 16:9, and the ask only comes at the very end. Ours open on a scored hook, run 13 s, are 9:16, and put the product in hand from frame 1.

## How the ads are made (so one take is enough)

1. Omni makes the **picture only**, plus page and pen sounds. It doesn't make a voice or text, because a garbled word or misspelled caption would force a retake.
2. The voice is ElevenLabs **Eryn**: test on Flash with one take, then the final on v4 with one take.
3. Captions and the end card are burned in locally, the same way as the earlier split ads. Zoom in about 4% to hide the Gemini mark.
4. The real product goes in as reference images, so the cover and pages are ours and not invented.

## Paste into Flow (Agent mode)

```
Model: Omni 1.2 (video)
Aspect ratio: 9:16 vertical
Length: 13 seconds
Outputs: exactly 1 per video, no variations
Quality: 720p

Attach these reference images first (from refs/):
  K1_keepsake_cover.png, K2_keepsake_week_spread.png, K3_keepsake_memories_spread.png
  B1_budget_100_envelopes.png, B2_budget_1000_savings.png, B3_budget_ipad.jpg

1. Name: keepsake_reel_omni12
   Kind: video, references K1, K2, K3
   Description: (paste PROMPT A below)

2. Name: budget_reel_omni12
   Kind: video, references B1, B2, B3
   Description: (paste PROMPT B below)
```

### PROMPT A: Keepsake Journal 2027

```
Vertical 9:16 overhead product video, 13 seconds, filmed straight down from directly above (top-down flat lay), like a real phone video from a small stationery shop. Set: a pale butter-yellow and white gingham tablecloth, warm natural window light from the left, soft real shadows. Props only at the edges of the frame: a round woven cork coaster, a white ceramic mug of tea, the corner of a wicker basket, a small pad of pink sticky notes, a sprig of pine. Hands: one woman's hands, light-medium skin, short nude nail polish, one thin gold ring, cream knit sweater cuffs. Her face never appears.

The product is the hardcover journal in <K1>: deep burgundy cover with a cream floral border. Keep the cover exactly as in <K1>. The inside pages look exactly like <K2> (weekly spread) and <K3> (adventures and Memories spread). Don't invent, change or add any text, letters or logos anywhere.

0-2.5 s: Wide top-down shot. The table is empty for a split second, then her right hand slides the closed journal from <K1> into the center of the frame and taps the cover twice.
2.5-6 s: She opens the journal flat to the weekly spread from <K2> and smooths both pages with her palms. The camera slowly pushes in a little.
6-9 s: Cut to a closer top-down shot. She flips a few pages forward to the spread from <K3> and writes a short line on the right-hand page with a black fine-liner pen. Show the pen moving. The handwriting is small and can't be read.
9-13 s: Cut back to the wide top-down shot. She closes the journal, squares it to the camera, rests her hands on either side for a moment, then lifts both hands out of frame. Hold on the cover, still and centered, for the last 1 second.

Camera: locked-off overhead with a slight natural handheld feel. Sharp focus on the journal, true-to-life color. The only camera move is the gentle push-in at 2.5-6 s.
Audio: room sound only: the soft thump of the book on the table, pages turning, a pen scratching on paper. No voice, no speech, no music.
Avoid: any on-screen text, subtitles, captions, logos or watermarks; a face; extra books or extra hands; warped, melting or blank pages; the cover changing color or design.
```

### PROMPT B: 2027 Budget Reset Bundle

```
Vertical 9:16 overhead product video, 13 seconds, filmed straight down from directly above (top-down flat lay), like a real phone video from a small stationery shop. Set: a pale butter-yellow and white gingham tablecloth, warm natural window light from the left, soft real shadows. Props only at the edges of the frame: a round woven cork coaster, a white ceramic mug of coffee, a small white calculator, a glass jar of colored pencils, a small pad of pink sticky notes. Hands: one woman's hands, light-medium skin, short nude nail polish, one thin gold ring, cream knit sweater cuffs. Her face never appears.

The products are US Letter printed pages that look exactly like <B1> (100 envelopes grid) and <B2> ($1,000 savings circles), and an iPad showing the page in <B3>. Keep the layouts exactly as the references. Don't invent, change or add any text, numbers, letters or logos anywhere.

0-3 s: Starts mid-action. Close top-down shot of the page from <B1>. Her right hand is already coloring in one numbered box with a sage-green colored pencil. Two other boxes are already colored sage green.
3-5.5 s: Cut to the page from <B2>. She colors in one circle sage green with quick, neat strokes. Three circles are already filled.
5.5-8 s: Cut to a wide top-down shot. She fans out a small stack of five or six printed savings pages across the table, like a hand of cards. Each page has a different simple grid, all in the same cream, pink and sage style as <B1> and <B2>.
8-10 s: Her left hand slides the iPad from <B3> into the frame next to the pages, screen facing up and lit.
10-13 s: Same wide shot. She sets the pencil down neatly across the top page, rests her hand for a moment, then lifts both hands out of frame. Hold the finished flat lay, still, for the last 1 second.

Camera: locked-off overhead with a slight natural handheld feel. Sharp focus on the paper, true-to-life color.
Audio: room sound only: pencil on paper, the soft shuffle of pages, the iPad touching the table. No voice, no speech, no music.
Avoid: any on-screen text, subtitles, captions, logos or watermarks; a face; cash or credit cards; a laptop; extra hands; warped, melting or blank pages; the page layouts changing.
```

## Voiceover (Eryn) and timing

Hooks scored with `hookscore.py`. Beats timed with `beats.py`. The edit trims each clip to the end of the voice plus about 1.5 s on the end card.

### Keepsake, about 13 s (hook formula 2 Negative Command, then 12 The Objection)

| Time | Voice | On-screen card (6 words max) |
|---|---|---|
| 0-2.5 | Stop letting 2027 disappear like 2026 did. | Don't lose 2027 too |
| 2.5-6 | Never finish a journal? It's one page a week, already dated. | One page a week. Dated. |
| 6-8.5 | A Memories page closes out each month. | A Memories page every month |
| 8.5-12 | Your name goes on the cover. That's your 2027, kept. | Your name on the cover |
| 12-13.5 | (silence) | End card: The Keepsake Journal 2027 · Link in bio |

Hook score 83 (strong). The end loops back to the hook on "2027". No price shown. The Christmas line stays out because it expires today.

### 2027 Budget Reset, about 12.5 s (hook formula 2 Negative Command, then 12 The Objection)

| Time | Voice | On-screen card |
|---|---|---|
| 0-3 | Stop budgeting in your head. Color a box. | Stop budgeting in your head |
| 3-5.5 | Hate budgeting? Save ten dollars, color one in. | Save $10. Color one in. |
| 5.5-8 | Twelve savings challenges. A spreadsheet. An app. | 12 challenges + sheet + app |
| 8-9.5 | All dated for 2027. | All dated 2027 |
| 9.5-12 | Start the year calm, one box at a time. | One box at a time |
| 12-13 | (silence) | End card: 2027 Budget Reset · Link in bio |

Hook score 87 (strong). The end loops back to the hook on "box". "Save $10, color one in" is true for the $1,000 savings page (100 circles of $10).

## Captions

Instagram (Job A: the video carries the hook)

Keepsake:
```
A page a week, a Memories page every month, and your name on the cover. That's the whole idea.

The Keepsake Journal 2027 is a personalized hardcover memory journal, already dated, so you never face a blank page. It's a lovely gift for mom, or for yourself.

Tap the link in bio to see inside.

#keepsakejournal #memoryjournal #2027planner #giftformom #journaling
```

Budget Reset:
```
Color a box every time you save. It's the easiest budget habit to keep in 2027.

The 2027 Budget Reset has 12 printable savings challenges (100 envelopes, $1,000 savings, no-spend month and more), plus a budget spreadsheet and app, all dated for 2027.

Tap the link in bio to start.

#savingschallenge #budgetplanner #100envelopechallenge #2027budget #moneygoals
```

YouTube Shorts titles:
- Keepsake: `Stop letting 2027 disappear | Keepsake Journal 2027 #shorts`
- Budget: `Stop budgeting in your head: color a box #savingschallenge #shorts`
YouTube descriptions can carry the full URL: ew-studio.store/keepsake-journal and ew-studio.store/p/budget-2027-bundle.

Label both as AI-made on Instagram and YouTube (the scene and hands are AI, the pages are real).
