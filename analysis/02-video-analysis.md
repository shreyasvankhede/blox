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
`analysis/scripts/analyze_video.py`: every frame decoded through ffmpeg at **30 fps** (24/60/30-fps sources are resampled; 24-fps sources therefore contain a duplicate frame every 5th frame), 135×240 RGB. Per frame: luma, saturation, mean |Δluma|, colour-histogram distance (8³ bins), Farnebäck optical-flow magnitude, and structural correlation of a 24×42 grey thumbnail with the previous frame. **Cut rule (v2):** (histogram distance ≥ 0.38 **or** |Δluma| ≥ 22 and ≥ 3.5× the median of the previous 12 frames) **and** structural correlation < 0.65, de-duplicated within 4 frames. Audio: 16 kHz RMS per 1/30 s and faster-whisper `small.en` word timestamps (±~0.1 s). Outputs per video: `frames.csv` (every frame), `summary.json`, contact sheets (`sheets/vNN/`), and `data/metrics.md` (one consistent table, produced by `summarize_all.py`).

**Verification, and one detector bug found by it.**
- v1 detector (colour histogram only) was checked by the Director against contact sheets for v03 (25 shots, all distinct) and v02 (65 shots, all real, incl. 3 flicker cuts 31.2/31.5/31.9 s). v01 and v11 overview sheets agreed with the shot lengths.
- When the held-out v07 was opened, the v1 detector reported **103 cuts** (median shot 0.23 s). The contact sheet showed this was wrong: party strobe lights flip colours every ~0.2 s inside one continuous shot (e.g. the DJ's face alternates green/grey 21.77–23.84 s). A colour-histogram detector reads each flip as a cut.
- **v2 fix:** require a structural change as well. v07 dropped to 42 cuts (median 1.50 s). On the lists verified earlier, v2 keeps **60 of 64** (v02) and **23 of 24** (v03) true cuts, i.e. it loses roughly 5 % of real cuts, mostly between near-identical shots. v09 (47 → 38) and v11 (61 → 55) also dropped; those drops were not individually checked, so treat their cut counts as ±10 %.
- All numbers in this document come from the v2 run. v1 results are kept in the log only. Not checked frame-by-frame: v01, v04, v05, v06, v08, v09, v10, v11 beyond the overview sheets.
- Limitations that remain: a fast whip-pan can look like a cut and a dissolve can hide one; flashes inside a shot (v03 glow at 20.1 s) are only filtered by the structural check.
**Not measured:** caption OCR (captions were judged from sampled frames), music/SFX separation, loudness normalisation, resolution/sharpness.

## 4. Per-video analysis
Tags: **[O]** observed (video + time/frame, 30 fps → frame = 30·t), **[I]** inferred.

### v01 – "Every night our parents send us outside" (62.3 s, 60 cuts, 9.6/10 s, median shot 0.93 s, 276 words, 268 wpm)
- **Hook 0–3 s [O]:** narration starts at 0.00 s: "In this town, parents send their kids outside every single night." (ends 2.8 s) then the sound-gag "Hush, hush, hush!" (2.8 s). Picture: night aerial of a street (0.0 s) → cut at 0.63 s (frame 19) → kids in pajamas by 0.8 s.
- **Open loops [O]:** (1) why do parents send kids out? asked at 0–3 s; (2) "We all have a theory" 30.7–36.4 s; (3) "I couldn't wait that long" 41.7 s → plan 42.9–51.8 s; (4) **never closed**: last words "opened the door and…" 59.8–61.9 s.
- **Beat map [O]:** rule 0–3 · routine gags 3–18 (baby, Tommy, dog) · escalation 22.6–30 (snowstorm, Valentine's, babies) · theories 30.7–36.4 · asks parents 36.4–41 · plan 42.9–51.8 · execution 52.9–59.8 · cliffhanger 59.8–62.3.
- **Cut rhythm [O]:** 9.0 / 9.0 / 10.2 cuts per 10 s in 0–10 / 10–30 / 30–end (flat); 86 % of sentence starts within ±0.2 s of a cut (chance 40 %). Camera/subject moving in 38 % of shots (24-fps caveat).
- **Environment [O]:** one street at night + a few interiors (clock "9:00" 4.5 s; stairs 54.5 s; top-down street 52.5 s). One consistent low-poly stylised look. Device = the clock / "HUSS" shirt / pajamas.
- **Audio [O/I]:** speech −19.3 dB mean, −24.8 dB in pauses → a continuous bed under the voice [I]; no separation attempted.
- **Captions [O sampled]:** one small lowercase word, centre-lower, e.g. "town" 0.5 s; shouted words in caps ("HUSS!" 2.8 s).
- **Ending [O]:** last word 61.9 s, video ends 62.3 s; the final frame (62.28 s) is the same aerial as the opening with "HUSS!" → **seamless loop**.

### v02 – "He Could See One Word Above Everyone's Head" (45.4 s, 60 cuts, 13.2/10 s, median 0.63 s, 187 words, 247 wpm)
- **Hook [O]:** 0.00 s "Ever since Noah was a kid, every person he met had a single word floating above their head." (ends 4.4 s). First visible floating word ("Deer", large, red, in-world) at 4.07 s – **the latest signature visual of the 9** (others ≤3.0 s). Static swing shot, then close-up on the jersey at 1.37 s.
- **Open loops [O]:** words make no sense (4.4–10.7) → mini-payoff "bridge" 11.4–17.8 s (≈ 40 % in) → main loop "Hello"/"He couldn't figure it out" 29.5–31.5 s → answered 33.9–39.9 s.
- **Beat map [O]:** premise 0–4.4 · confusion 4.4–11 · first payoff 11.4–19.6 · obsession 19.6–25 · "Hello" 25.6–31.5 · "days passed" (3 flicker cuts 31.2–31.9) · act 33.9 · reaction 36.1–39.9 · moral 39.9–45.4.
- **Cut rhythm [O]:** 11.0 / 14.0 / 13.6 per 10 s (highest of the open set); 2.5 shots per sentence; 95 % of shots have camera/subject motion; hit 83 % (chance 53 % - weak test at this cut rate).
- **Environment [O]:** ≥ 10 distinct sets in 45 s (swing, rooms, street, forest bridge, bus stop, bunk bed). The protagonist wears a **real footballer's name and number** (1.37 s) – do not copy.
- **Captions [O]:** full-line small subtitles near the bottom (~87 % height) **plus** a big red in-world floating word that *is* the story device.
- **Ending [O]:** moral line "…the one thing each person needed most" ends at 45.4 s (tail 0.1 s).

### v03 – "In This Town, You Can't Make a Sound" (29.8 s, 23 cuts, 7.7/10 s, median 1.07 s, 136 words, 274 wpm)
- **Hook [O]:** 0.00 s "In this town, you can't make a sound." (ends 1.8 s) then "If you do, a monster shows up and eats you." (3.5 s). Frame 2 (0.07 s) is a motion-blurred whip that resolves onto the character by 0.4 s; the monster is visible at 2.4 s.
- **Story [O]:** revenge/comeuppance. Bully tries 3 ways to make the quiet girl scream (9.3–15.2) → escalation (16.3) → reveal at 22.1–24.7 ("The monster bowed to Maya… she was the monster's owner") → chase 25.8 → **explicit CTA** "leave a like" 27.9 s with an on-screen Subscribe button graphic from 28.3 s – the only video with a CTA.
- **Cut rhythm [O]:** slower open (5.0 cuts/10 s in 0–10 s) then 9.1; last cut at 28.0 s.
- **Captions [O]:** one word at a time, white, bold, black outline, centre-lower. Densest narration of all (274 wpm).

### v04 – "In This World, GRASS is deadly" (51.7 s, 37 cuts, 7.2/10 s, median 1.35 s, 224 words, 260 wpm)
- **Hook [O]:** 0.00 s "In this world, grass is deadly." (ends 1.3 s) "One touch and you won't survive for a second." Whip-blur frame 0.0 s; red skull on grass at 0.8 s; red-tinted dying character 1.8–2.4 s; wall 3.0 s. Rule + consequence + visual inside 2.9 s.
- **Story [O]:** quest of a curious boy. Fire/explosion 26.3 s; fall 40.0 s; "braced for impact" 42.7 s; reveal **"Welcome back, Master."** 51.1 s = last line, no resolution (cliffhanger).
- **Rhythm [O]:** slowest cuts of the set (7.2/10 s, 6 shots > 2 s, longest sentences – median 12 words), 71 % of shots moving. Hit rate on sentence starts 94 % (chance 28 %).
- **Captions [O]:** 1–2 words, caps, white with outline ("WORLD GRASS", "SURVIVE FOR", "BUT SOMEHOW / HIS EYES").

### v05 / v06 – "every huss makes your head bigger / neck longer" (62.1 s & 64.2 s; 63 & 66 cuts; 10.1 & 10.3 per 10 s; 278 & 294 words; 269 & 275 wpm)
- **One script template, one noun swapped [O].** Beats land at the same proportions: rule 0–2.2 / 2.5 s · "But me?" 17.7 % / 20.4 % · "Then it got worse" 31.9 % / 34.4 % · "That's when I got it" 59.0 % / 58.5 % · party 84 % / 84 % · callback "Hush, hush, hush!" 93 % / 93 %.
- **Hook [O]:** aerial of daytime town at 0.0 s (descending) → cut ≤ 0.8 s to a character close-up; exaggerated shocked face + "HUSS!" at 2.4 s; the first sentence is the rule (ends 2.2 / 2.5 s).
- **Story [O]:** absurd rule → 3 quick victim gags in ~8 s (2.7–10 s) → narrator is the odd one out ("But me? … never hushed") → mocked → escalation (floating / heads in clouds) → insight → comic action (3× "Down he came") → reward → **ironic inversion**: narrator hushes, grows, "nobody … brave enough to tell me the truth" (v05 59.8 s).
- **Ending [O]:** last frame of v05 is black (62.1 s); both end within 0.1 s of the last word.
- **Camera [O]:** flow > 0.5 px in only 29 % of frames; 39 % (v05) and 27 % (v06) of shots move (24-fps caveat; among the lowest motion in the set).

### v08 – "you only get three huss in your whole life" (60.1 s, 53 cuts, 8.8/10 s, median 1.00 s, 240 words, 245 wpm)
- **Hook [O]:** 0.00 s one long first sentence (ends 4.4 s: rule + "everyone wastes them on stupid stuff"), then "Except me." at 4.4 s. Aerial 0–0.8 s; three yellow dots over the hero's head visible 1.3–2.4 s (the **counter device**).
- **Device [O]:** the counter pays off as text: "Two left." 30.1 s → "One left." 48.5 s → "Zero left." 54.6 s → final line "Two left." 58.2 s (callback to the line at 30.1 s).
- **Ending [O]:** last word 58.8 s, black at 60.1 s (tail 1.3 s, longest of the set).

### v09 – "everyone gets one superpower, but only once" (49.0 s, 38 cuts, 7.8/10 s, median 1.10 s, 189 words, 232 wpm)
- **Hook [O]:** 0.00 s "In this world, everyone is born with a star-shaped mark on their hand." (ends 3.3 s); the full rule only completes at 9.2 s ("only once… gray scar"), the **slowest premise** of the set. Whip-blur first frame; glowing star mark on the hand at 1.3 s.
- **Beat map [O]:** rule → others waste it (12.4–17.3) → "But not Mason" 20.5 → mocked 23.5–28 → crisis (bus over bridge) 29.3 → payoff 33.7–38.7 → moral 41.8–49.0 ("…the lives you save can last a lifetime"). This is the only video that follows R1 of your skill almost step for step.
- **Captions [O sampled]:** 3–4-word chunks with emphasised keywords ("WORLD", "STAR").
- **Pacing [O]:** slowest narration of the open set (232 wpm), 7.8 cuts/10 s (9.0 / 6.5 / 8.4 by segment), median shot 1.10 s.

### v11 – "The Kid Who Could Phase Through Anything" (47.3 s, 55 cuts, 11.6/10 s, median 0.77 s, 193 words, 245 wpm)
- **Hook [O]:** 0.00 s "Ever since Asher was a kid, he could phase through anything." (ends 3.2 s). Whip-blur frame 0; teal translucent character with cyan highlighted "PHASE" caption at 1.8–2.4 s.
- **Story [O]:** 9 s of perks (3.2–12.5) → "Then one morning" 17.9 s → dread: silent car ride 21.7–33.2 s with unanswered cues ("nobody said a word" 23.2; "never answered" 28.7) → building 33.2–40.5 → **reveal 44.3–45.9 s "He'd been a ghost the entire time"**; video stops at 47.3 s (tail 0.0 s). The hook sentence plants a false belief, which makes the reveal reread-able [I].
- **Pacing [O]:** most pauses of the set (24 gaps > 0.25 s, 17.6 % of runtime) – used for suspense [I]. ~8 locations in 47 s. Caption = small full line with cyan/red keyword highlights.

## 5. Cross-video contrast (descriptive only – no controls)
Open set = the 9 videos analysed before the hold-out; "n=11" adds v07 and v10 *after* their predictions were graded (`04-validation.md`). Full per-video table: `data/metrics.md`.

| measure | open 9: range (median) | n=11: range (median) |
|---|---|---|
| length | 29.8–64.2 s (51.7) | 29.8–64.2 s (55.3) |
| words | 136–294 (224) | 136–294 (224) |
| narration speed | 232–275 wpm (260) = 3.9–4.6 words/s | **216–275 wpm** (260) |
| cuts per 10 s | 7.2–13.2 (9.6) | 6.9–13.2 (9.6) |
| median shot length | 0.63–1.35 s (0.93) | 0.63–1.50 s (0.93) |
| first shot length | 0.10–3.43 s (0.77) | 0.07–3.43 s (0.77); ≤ 1.3 s in 10/11, ≤ 1.0 s in 7/11 |
| shots per sentence | 1.1–2.5 (1.65) | 1.1–3.2 |
| words per sentence (median per video) | 5–12 (7) | 5–12 |
| median gap between sentences | 0.15–0.32 s (0.22) | 0.15–0.32 s (0.22) |
| time in gaps > 0.25 s | 1.7–19.2 % (7.9) | 1.7–19.2 % (7.9) |
| first sentence ends at | 1.2–4.3 s (2.5) | 1.2–4.3 s (2.5) |
| narration starts at | 0.00 s in 9/9 | 0.00 s in 11/11 |
| tail after last word | 0.0–1.3 s (0.1) | 0.0–1.3 s (0.1) |
| shots with camera/subject motion | 19–95 %, **two groups** | 5 videos 71–95 %; 6 videos 19–41 %; none between 41 and 71 |

Rhythm over time: cuts per 10 s in 0–10 / 10–30 / 30–end differ by at most 3.2 within each video in 10 of 11 (v03 is the exception: 5.0 → 9.1 → none after 28 s). **No ramp-up and no end slow-down.** [O]

**Cut-to-narration sync [O].** Sentence starts that coincide with a cut within ±0.2 s: **75–95 %** vs 27–53 % by chance (random times), in 11/11 videos. The cut is at or slightly before the first word: median offset −0.09 to +0.02 s (−0.05 to −0.09 s in 8 of 11; ~0.00 s in v10, v11 and v03, which are all 60 fps sources, though v02 and v04 are 60 fps too and do lead). Word-level sync (±0.12 s of any word) is *not* above chance because speech is so dense – only sentence-level sync is a real signal.

**Candidate patterns, graded** (n = 11 videos ≈ 4 creators; no control, so none is more than a strong default; the last column says how it did on the two held-out videos):
| pattern | support | tag | hold-out |
|---|---|---|---|
| Narration starts on frame 0, premise in the first sentence (ends ≤ 4.3 s) | 11/11 | [O] strong, maybe table stakes | ✔✔ |
| Signature visual (device/monster/effect) on screen by ≤ 3.0 s | 10/11 (v02 at 4.1 s) | [O] | ✔✔ |
| Burned-in captions from frame 0 | 11/11 | [O] table stakes | ✔✔ |
| A cut on (at or just before) every sentence start | 11/11 above chance | [O] strong | ✔✔ (lead of 50–90 ms only ✔ v07, ✘ v10) |
| Dense narration | 232–275 wpm in 10/11; 216 in v10 | [O] strong, lower bound softened | ✔ v07, ✘ v10 |
| Median shot 0.6–1.5 s, flat cadence | 11/11 | [O] | ✔ v10, ~✘ v07 (6.9 cuts/10 s, 1.5 s) |
| Ends ≤ 1.3 s after last word, no outro | 11/11 | [O] | ✔✔ |
| End on twist / callback / loop rather than a stated moral | 8/11 (moral in v02, v09, v10) | [O] | ✔ v07 callback; v10 moral |
| Recurring catchphrase at hook, middle and last line | 4 of 5 Shape A (v01, v05, v06, v07); v08 uses a counter callback | [O] low n | ✔ v07 |
| Whip-blur first frame | 5/11 (v03, v04, v09, v10, v11); 0/6 of v01, v02, v05, v06, v07, v08 | [O] | ✔ (v10 yes, v07 no) |
| Aerial first shot ≈ 0.6–1.2 s, then cut to a character | 5/5 Shape A (v01, v05, v06, v07, v08), 0/6 others | [O] | ✔ v07 |
| Camera/subject motion in most shots | 5 creators' videos 71–95 %; 6 others 19–41 % | [O] **splits by creator** | ✔ v07 (28 %), ✔ v10 (89 %) |
| One map | Shape A: one street/one set + interiors; Shape B: ~8–10 sets | [O] splits by creator | – |
| Explicit CTA | 1/11 (v03) | [O] too weak to be a rule | – |
| Real-person likeness / anime power auras | 3/11 (v02 footballer jersey, v10 NBA-style #6 jersey, v09 aura) | [O] a risk, not a recipe | – |

## Likely drop-off causes in *your* videos
You supplied no clips, so this is reasoned from the skill's design vs the evidence above, **[I] not measured**. See REPORT.md.
