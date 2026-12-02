# Steps 2–5 – Inventory, per-video analysis, contrast

## 2. Inventory
**11 videos, all "millions of views" (you confirmed). There are NO controls (underperformers) and NO clips of yours.** Consequence for step 5: the rule "controls must show it clearly less" cannot be applied. Everything below is *what million-view videos have in common*, never *what separates winners from losers*. Anything that is merely common (e.g. every Roblox short has captions) may be table stakes, not a cause. Each pattern is labelled accordingly.

| id | title (trimmed) | source fps | length | group |
|---|---|---|---|---|
| v01 | Every night our parents send us outside | 24 | 62.3 s | A "In this town… (hush)" |
| v02 | He Could See One Word Above Everyone's Head | 60 | 45.4 s | B "Ever since X…" |
| v03 | In This Town, You Can't Make a Sound | 60 | 29.8 s | C revenge |
| v04 | In This World, GRASS is deadly | 60 | 51.7 s | B/C "In this world…" quest |
| v05 | …every huss makes your head bigger | 24 | 62.1 s | A |
| v06 | …every huss makes your neck longer | 24 | 64.2 s | A |
| v07 | …everybody goes out partying except me | 24 | 60.8 s | A – **HELD OUT (sealed until step 9)** |
| v08 | …you only get three huss in your whole life | 24 | 60.1 s | A |
| v09 | In this world, everyone gets one superpower, but only once | 30 | 49.0 s | B "In this world…" (closest to your skill's R1) |
| v10 | The Boy Who Could Borrow People's Talent | 60 | 55.3 s | B – **HELD OUT (sealed until step 9)** |
| v11 | The Kid Who Could Phase Through Anything | 60 | 47.3 s | B |

Held-out choice: one from the 24 fps "In this town" series (v07) and one from the 60 fps "Ever since…" channel (v10), so each sealed video has siblings in the open set but they come from the two biggest clusters. I did not open v07 / v10 results (summary.json, sheets, transcript) until the predictions file was written.

**Effective sample size.** Visual style, fps and caption style show ~4 creator-clusters (A: 5 videos, same asset style, 24 fps; "viral shorts" channel: v02/v10/v11, 60 fps; "#stories": v03/v04; v09 alone). Cluster A is 5 of 11 videos and v05/v06 are the same script with one noun swapped. So "9 of 9" below means **~4 independent creators**, not 9.

## 3. Extraction (what was run)
`analysis/scripts/analyze_video.py`: every frame decoded through ffmpeg at **30 fps** (24/60/30-fps sources are resampled; 24-fps sources therefore contain a duplicate frame every 5th frame), 135×240 RGB. Per frame: luma, saturation, mean |Δluma|, colour-histogram distance (8³ bins), Farnebäck optical-flow magnitude. Cut = hist-distance ≥ 0.38 **or** (|Δluma| ≥ 22 and ≥ 3.5× median of previous 12 frames), de-duplicated within 4 frames. Audio: 16 kHz RMS per 1/30 s and faster-whisper `small.en` word timestamps (±~0.1 s). Outputs per video: `frames.csv` (every frame), `summary.json`, contact sheets (`sheets/vNN/`).
**Director verification of cut lists against contact sheets:** v03 (25 shots) – every thumbnail a distinct shot, no misses seen; v02 (65 shots, fastest) – all cuts real, incl. 3 flicker cuts 31.2/31.5/31.9 s ("days passed"); v01, v11 overview sheets agree with the shot lengths. Not checked frame-by-frame for the other six; their numbers are used only as ranges. Known limitation: a very fast whip-pan can look like a cut and a dissolve can hide one.
**Not measured:** caption OCR (captions were judged from sampled frames), music/SFX separation, loudness normalisation, resolution/sharpness.

## 4. Per-video analysis
Tags: **[O]** observed (video + time/frame, 30 fps → frame = 30·t), **[I]** inferred.

### v01 – "Every night our parents send us outside" (62.3 s, 63 cuts, 10.1/10 s, median shot 0.88 s, 276 words, 268 wpm)
- **Hook 0–3 s [O]:** narration starts at 0.00 s: "In this town, parents send their kids outside every single night." (ends 2.8 s) then the sound-gag "Hush, hush, hush!" (2.8 s). Picture: night aerial of a street (0.0 s) → cut at 0.63 s (frame 19) → kids in pajamas by 0.8 s.
- **Open loops [O]:** (1) why do parents send kids out? asked at 0–3 s; (2) "We all have a theory" 30.7–36.4 s; (3) "I couldn't wait that long" 41.7 s → plan 42.9–51.8 s; (4) **never closed**: last words "opened the door and…" 59.8–61.9 s.
- **Beat map [O]:** rule 0–3 · routine gags 3–18 (baby, Tommy, dog) · escalation 22.6–30 (snowstorm, Valentine's, babies) · theories 30.7–36.4 · asks parents 36.4–41 · plan 42.9–51.8 · execution 52.9–59.8 · cliffhanger 59.8–62.3.
- **Cut rhythm [O]:** 9.0 / 9.5 / 10.8 cuts per 10 s in 0–10 / 10–30 / 30–end (flat); 89 % of sentence starts within ±0.2 s of a cut (chance 41 %). Camera moving in ~38 % of shots (24-fps caveat).
- **Environment [O]:** one street at night + a few interiors (clock "9:00" 4.5 s; stairs 54.5 s; top-down street 52.5 s). One consistent low-poly stylised look. Device = the clock / "HUSS" shirt / pajamas.
- **Audio [O/I]:** speech −19.3 dB mean, −24.8 dB in pauses → a continuous bed under the voice [I]; no separation attempted.
- **Captions [O sampled]:** one small lowercase word, centre-lower, e.g. "town" 0.5 s; shouted words in caps ("HUSS!" 2.8 s).
- **Ending [O]:** last word 61.9 s, video ends 62.3 s; the final frame (62.28 s) is the same aerial as the opening with "HUSS!" → **seamless loop**.

### v02 – "He Could See One Word Above Everyone's Head" (45.4 s, 64 cuts, 14.1/10 s, median 0.63 s, 187 words, 247 wpm)
- **Hook [O]:** 0.00 s "Ever since Noah was a kid, every person he met had a single word floating above their head." (ends 4.4 s). First visible floating word ("Deer", large, red, in-world) at 4.07 s – **the latest signature visual of the 9** (others ≤3.0 s). Static swing shot, then close-up on the jersey at 1.37 s.
- **Open loops [O]:** words make no sense (4.4–10.7) → mini-payoff "bridge" 11.4–17.8 s (≈ 40 % in) → main loop "Hello"/"He couldn't figure it out" 29.5–31.5 s → answered 33.9–39.9 s.
- **Beat map [O]:** premise 0–4.4 · confusion 4.4–11 · first payoff 11.4–19.6 · obsession 19.6–25 · "Hello" 25.6–31.5 · "days passed" (3 flicker cuts 31.2–31.9) · act 33.9 · reaction 36.1–39.9 · moral 39.9–45.4.
- **Cut rhythm [O]:** 14.0 / 14.5 / 13.6 per 10 s (flat; highest of all); 2.9 words per shot; 95 % of shots have camera/subject motion.
- **Environment [O]:** ≥ 10 distinct sets in 45 s (swing, rooms, street, forest bridge, bus stop, bunk bed). The protagonist wears a **real footballer's name and number** (1.37 s) – do not copy.
- **Captions [O]:** full-line small subtitles near the bottom (~87 % height) **plus** a big red in-world floating word that *is* the story device.
- **Ending [O]:** moral line "…the one thing each person needed most" ends at 45.4 s (tail 0.1 s).

### v03 – "In This Town, You Can't Make a Sound" (29.8 s, 24 cuts, 8.0/10 s, median 1.07 s, 136 words, 274 wpm)
- **Hook [O]:** 0.00 s "In this town, you can't make a sound." (ends 1.8 s) then "If you do, a monster shows up and eats you." (3.5 s). Frame 2 (0.07 s) is a motion-blurred whip that resolves onto the character by 0.4 s; the monster is visible at 2.4 s.
- **Story [O]:** revenge/comeuppance. Bully tries 3 ways to make the quiet girl scream (9.3–15.2) → escalation (16.3) → reveal at 22.1–24.7 ("The monster bowed to Maya… she was the monster's owner") → chase 25.8 → **explicit CTA** "leave a like" 27.9 s with an on-screen Subscribe button graphic from 28.3 s – the only video with a CTA.
- **Cut rhythm [O]:** slower open (5.0 cuts/10 s in 0–10 s) then 9.6; last cut at 28.0 s.
- **Captions [O]:** one word at a time, white, bold, black outline, centre-lower. Densest narration of all (274 wpm).

### v04 – "In This World, GRASS is deadly" (51.7 s, 37 cuts, 7.2/10 s, median 1.35 s, 224 words, 260 wpm)
- **Hook [O]:** 0.00 s "In this world, grass is deadly." (ends 1.3 s) "One touch and you won't survive for a second." Whip-blur frame 0.0 s; red skull on grass at 0.8 s; red-tinted dying character 1.8–2.4 s; wall 3.0 s. Rule + consequence + visual inside 2.9 s.
- **Story [O]:** quest of a curious boy. Fire/explosion 26.3 s; fall 40.0 s; "braced for impact" 42.7 s; reveal **"Welcome back, Master."** 51.1 s = last line, no resolution (cliffhanger).
- **Rhythm [O]:** slowest cuts of the set (7.2/10 s, 6 shots > 2 s, longest sentences – median 12 words), 71 % of shots moving. Hit rate on sentence starts 94 % (chance 28 %).
- **Captions [O]:** 1–2 words, caps, white with outline ("WORLD GRASS", "SURVIVE FOR", "BUT SOMEHOW / HIS EYES").

### v05 / v06 – "every huss makes your head bigger / neck longer" (62.1 s & 64.2 s; 64 & 67 cuts; 10.3 & 10.4 per 10 s; 278 & 294 words; 269 & 275 wpm)
- **One script template, one noun swapped [O].** Beats land at the same proportions: rule 0–2.2 / 2.5 s · "But me?" 17.7 % / 20.4 % · "Then it got worse" 31.9 % / 34.4 % · "That's when I got it" 59.0 % / 58.5 % · party 84 % / 84 % · callback "Hush, hush, hush!" 93 % / 93 %.
- **Hook [O]:** aerial of daytime town at 0.0 s (descending) → cut ≤ 0.8 s to a character close-up; exaggerated shocked face + "HUSS!" at 2.4 s; the first sentence is the rule (ends 2.2 / 2.5 s).
- **Story [O]:** absurd rule → 3 quick victim gags in ~8 s (2.7–10 s) → narrator is the odd one out ("But me? … never hushed") → mocked → escalation (floating / heads in clouds) → insight → comic action (3× "Down he came") → reward → **ironic inversion**: narrator hushes, grows, "nobody … brave enough to tell me the truth" (v05 59.8 s).
- **Ending [O]:** last frame of v05 is black (62.1 s); both end within 0.1 s of the last word.
- **Camera [O]:** flow > 0.5 px in only 29 % of frames, 28–40 % of shots (24-fps caveat; still the lowest motion in the set).

### v08 – "you only get three huss in your whole life" (60.1 s, 54 cuts, 9.0/10 s, median 1.00 s, 240 words, 245 wpm)
- **Hook [O]:** 0.00 s one long first sentence (ends 4.4 s: rule + "everyone wastes them on stupid stuff"), then "Except me." at 4.4 s. Aerial 0–0.8 s; three yellow dots over the hero's head visible 1.3–2.4 s (the **counter device**).
- **Device [O]:** the counter pays off as text: "Two left." 30.1 s → "One left." 48.5 s → "Zero left." 54.6 s → final line "Two left." 58.2 s (callback to the line at 30.1 s).
- **Ending [O]:** last word 58.8 s, black at 60.1 s (tail 1.3 s, longest of the set).

### v09 – "everyone gets one superpower, but only once" (49.0 s, 47 cuts, 9.6/10 s, median 1.00 s, 189 words, 232 wpm)
- **Hook [O]:** 0.00 s "In this world, everyone is born with a star-shaped mark on their hand." (ends 3.3 s); the full rule only completes at 9.2 s ("only once… gray scar"), the **slowest premise** of the set. Whip-blur first frame; glowing star mark on the hand at 1.3 s.
- **Beat map [O]:** rule → others waste it (12.4–17.3) → "But not Mason" 20.5 → mocked 23.5–28 → crisis (bus over bridge) 29.3 → payoff 33.7–38.7 → moral 41.8–49.0 ("…the lives you save can last a lifetime"). This is the only video that follows R1 of your skill almost step for step.
- **Captions [O sampled]:** 3–4-word chunks with emphasised keywords ("WORLD", "STAR").
- **Pacing [O]:** slowest narration (232 wpm), mid cut rate.

### v11 – "The Kid Who Could Phase Through Anything" (47.3 s, 61 cuts, 12.9/10 s, median 0.77 s, 193 words, 245 wpm)
- **Hook [O]:** 0.00 s "Ever since Asher was a kid, he could phase through anything." (ends 3.2 s). Whip-blur frame 0; teal translucent character with cyan highlighted "PHASE" caption at 1.8–2.4 s.
- **Story [O]:** 9 s of perks (3.2–12.5) → "Then one morning" 17.9 s → dread: silent car ride 21.7–33.2 s with unanswered cues ("nobody said a word" 23.2; "never answered" 28.7) → building 33.2–40.5 → **reveal 44.3–45.9 s "He'd been a ghost the entire time"**; video stops at 47.3 s (tail 0.0 s). The hook sentence plants a false belief, which makes the reveal reread-able [I].
- **Pacing [O]:** most pauses of the set (24 gaps > 0.25 s, 17.6 % of runtime) – used for suspense [I]. ~8 locations in 47 s. Caption = small full line with cyan/red keyword highlights.

## 5. Cross-video contrast (descriptive only – no controls)
| measure | range over the 9 open videos | median |
|---|---|---|
| length | 29.8–64.2 s | 51.7 |
| words | 136–294 | 224 |
| narration speed | **232–275 wpm** (3.9–4.6 words/s) | 260 |
| cuts per 10 s | 7.2–14.1 | 10.1 |
| median shot length | 0.63–1.35 s | 0.88 |
| first shot length | 0.10–3.43 s (8/9 ≤ 1.3 s, 7/9 ≤ 1.0 s) | 0.77 |
| words per sentence (median) | 5–12 | 7 |
| median gap between sentences | 0.15–0.32 s | 0.22 |
| time in gaps > 0.25 s | 1.7–19.2 % | 7.9 % |
| narration starts at | 0.00 s in 9/9 | – |
| tail after last word | 0.0–1.3 s | 0.1 |

Rhythm over time: cuts per 10 s in 0–10 / 10–30 / 30–end stay within 2.4 of each other in 8 of 9 videos (v03 starts slower: 5.0 vs 9.6, and has no cuts after 28 s). **There is no ramp-up and no end slow-down.** [O]

**Cut-to-narration sync [O].** Sentence starts that coincide with a cut within ±0.2 s: 75–95 % vs 28–55 % by chance (random times), in 9/9 videos; the cut leads the first word by a median 0.05–0.09 s in 7 of 9 (v03 +0.02, v11 +0.01). Word-level sync (±0.12 s of any word) is *not* above chance because speech is so dense – only sentence-level sync is a real signal.

**Candidate patterns, graded** (n = 9 open videos ≈ 4 creators; no control, so none is more than "default"):
| pattern | support | tag |
|---|---|---|
| Narration starts on frame 0, premise stated in the first sentence | 9/9 | [O] strong, maybe table stakes |
| Signature visual (device/monster/effect) on screen by ≤ 3.0 s | 8/9 (v02 at 4.1 s) | [O] |
| Burned-in captions from frame 0 | 9/9 | [O] table stakes |
| Cut on every sentence start (cut leads word by ~0.05–0.09 s) | 9/9 above chance | [O] strong |
| Dense narration 232–275 wpm | 9/9 | [O] strong (contradicts skill) |
| Median shot ≈ 0.6–1.35 s, flat cadence | 9/9 | [O] |
| Ends ≤ 1.3 s after last word, no outro | 9/9 | [O] |
| End on twist / callback / loop / cliffhanger rather than a stated moral | 7/9 (moral in v02, v09 only) | [O] |
| Recurring catchphrase/gag at start, middle, end | 3/4 of A (v01, v05, v06); v08 uses a counter callback | [O] low n |
| Whip-blur first frame | 4/9 (v03, v04, v09, v11), 0/5 for A and v02 | [O] |
| Aerial first shot lasting ≈ 0.6–1.0 s, then cut to a character | 4/4 open Family-A videos (v01, v05, v06, v08), 0/5 others | [O] |
| Camera/subject motion in most shots | B/C: 71–95 %; A: 20–46 % | [O] **splits by creator** |
| One map | A: one street; B: 6–12 sets | [O] splits by creator |
| Explicit CTA | 1/9 (v03) | [O] too weak to be a rule |
| Real-person likeness (jersey), anime aura (v02, v09) | 2/9 | [O] a risk, not a recipe |

## Likely drop-off causes in *your* videos
You supplied no clips, so this is reasoned from the skill's design vs the evidence above, **[I] not measured**. See REPORT.md.
