# Evidence behind the rules

Read this before changing a number in SKILL.md. Videos are described in words and numbers only; no scripts, frames, characters or audio from them are reproduced here. Full per-video work, contact sheets and scripts live outside the skill in the project's `analysis/` folder.

## Scope and honest limits
- **Sample:** 11 vertical Roblox story Shorts, each with millions of views, 30-64 s, from about **4 independent creators** *(creator grouping is inferred from frame rate, art style and caption style; not confirmed)* (five 24-fps "in this town, absurd rule" videos from one creator, three 60-fps "ever since X was a kid" videos from one channel, two "stories" videos from another, one more). Two of the five same-creator videos share a script with one noun swapped. "11 of 11" therefore means roughly 4 creators, not 11.
- **No controls.** Every video is a success. The evidence shows what successful videos *have in common*, never what separates them from unsuccessful ones. Anything universal (burned-in captions, speech from frame 0) may be table stakes rather than a cause. Rules are written as **strong defaults**, not laws.
- **Method:** every frame decoded at 30 fps (24-fps sources are resampled, which duplicates every 5th frame); cuts from colour-histogram change + pixel spikes + a structural-correlation check; Whisper `small.en` word times (±~0.1 s); contact sheets for visual checks.
- **A detector bug was found by the held-out check:** a colour-only cut detector read party strobe lights as 103 cuts in a video that has ~42. The structural check fixed it and keeps ~95 % of true cuts (60 of 64 and 23 of 24 on lists verified by eye). Cut counts are good to about ±10 %.
- **Not measured:** caption OCR (judged from sampled frames), music/SFX, loudness, resolution, retention or analytics (none were available).
- **Validation:** predictions for 2 held-out videos were written down before they were opened; 20 of 25 checks held, 2 partly held, 2 failed and 1 was undecided by design; the rules behind the misses were weakened (see the end).

## Rules: what, why, evidence, confidence, chosen over
Status: KEEP = original rule unchanged by the evidence; STRENGTHEN; NEW; PENDING = evidence contradicts the original, creator decides (D-number); WEAKEN.

| id | rule | status | evidence | confidence | chosen over |
|---|---|---|---|---|---|
| E1 | Narration starts on frame 0 and the first sentence states the premise, ending by ~4.3 s | NEW | 11/11 start at 0.00 s; first sentence ends 1.2-4.3 s (median 2.5 s) | high that it is common; unknown how much it causes | a slower story-setting intro; the original skill's hook was only a sentence template |
| E2 | A signature visual (device, monster, effect) is on screen by ~3 s | STRENGTHEN (original R3 only said "give the world a device") | 10/11 by 3.0 s (examples at 0.8, 1.3, 1.3, 1.8, 2.4 s); slowest 4.1 s | medium-high | showing the device only when the rule is explained |
| E3 | Every sentence start is a cut, at or just before the first word | STRENGTHEN (original: "line starts = shot starts") | sentence starts within 0.2 s of a cut: 75-95 % vs 27-53 % by chance, 11/11; median offset -0.09 to +0.02 s | high | word-level syncing (not above chance) |
| E4 | Burned-in captions from frame 0 | NEW default (strengthens the original per-user allowance; not a contradiction) | 11/11 | high that it is universal; may be table stakes | captions added later in an editor |
| E5 | Two story shapes: A first-person comedy with a repeatable template, B third-person twist/moral | NEW | A: 5 videos (two with identical beat proportions); B/C: 6 videos | medium (few creators) | the single "In this world..." shape of the original |
| E6 | Running catchphrase at hook, middle and last line (Shape A) | NEW | 4 of 5 Shape-A videos; 5th uses a counter callback | low-medium (one creator) | ending on a new, unrelated line |
| E7 | Ending: twist, callback or loop are at least as common as a stated moral | PENDING D4 | moral 3/11, twist 3, callback 4, loop 1; all stop within 1.3 s of last word (median 0.1 s) | medium-high | original: one-line moral echoing the opening |
| E8 | Narration speed and length | PENDING D1 | 136-294 words (median 224); 216-275 wpm (median 260); 30-64 s (median 55 s); original ~110-130 words ≈ 145 wpm | high on the measurement; whether it helps *your* retention is unknown | original TTS-default pace |
| E9 | Shot length / cut rate / first shot | PENDING D2 | median shot 0.63-1.50 s (median 0.93); 6.9-13.2 cuts per 10 s; flat across the video in 10/11; first shot <= 1.3 s in 10/11 (median 0.77 s); 1.1-3.2 shots per sentence | medium-high | original 1-2 shots per line, 2 s aerial hook |
| E10 | Camera motion | PENDING D3 | shots with motion: 71-95 % in 5 videos, 19-41 % in 6, none between; groups are different creators | high on the measurement; it is a style split | original: move almost every shot |
| E11 | Line gaps and end tail | PENDING D5 | median sentence gap 0.22 s (0.15-0.32); dead air 1.7-19.2 % (median 7.9 %) vs original ~13 %; tail 0.0-1.3 s (median 0.1 s) vs original +0.8 s | medium; word times ±0.1 s | original 0.30 + 0.12 s gaps |
| E12 | Caption chunk size | KEEP default 3, option 1-2 | 7/11 show 1-2 words, 1 shows 3-4, 3 show full lines | low (style) | forcing one style |
| E13 | One map, 3-4 areas | KEEP (cost rule) | Shape A stays on one street/one set; two Shape B videos use ~8-10 sets | n/a | making it an evidence rule |
| E14 | Whip-blur first frame | NEW (option) | 5/11 (all in 3 creators), 0 of the 6 others | low-medium; untested in Studio | always starting on an aerial |
| E15 | Originality guard | NEW | 3/11 used a real athlete's name/jersey or an anime-style aura | n/a (risk, not recipe) | copying what top videos did |
| E16 | Explicit call to action | not a rule | 1/11 | too weak | - |

## Pending decisions in detail (the creator decides; defaults stay on the original value)
- **D1 length and speed.** Measured 216-275 wpm vs the original ~145 wpm. At 260 wpm a 50 s video holds ~215 words, not ~120. Risk of adopting: a read this fast needs punchier writing and a TTS that stays clear at 1.4-1.6x; try one episode and compare retention.
- **D2 cut density.** Original plan gives a shot every ~1.2-2.9 s; the references change shot about every 0.9 s. Adopting D2 implies more shots to build and animate (cost) and is only sensible together with D1.
- **D3 camera motion.** Both styles reached millions. Choose on build cost and look: constant motion vs mostly steady shots with character animation.
- **D4 ending.** Write the original moral ending and one alternative, creator picks. Alternatives have more support (8/11) but all are small samples from few creators.
- **D5 tightness.** Small timing changes (gap ~0.2 s, tail <= 0.3 s); easy to undo.
- **Captions** are on by default because 11/11 have them; the original allowance to turn them off for editor-made captions stands, but nothing else in the pipeline makes captions.

## Other facts worth keeping
- Shape-A beats as % of runtime (same-template pair): rule 0-4, victim gags 5-18, narrator-is-the-exception 18-20 (one video 7), escalation 32-34 (others 28-45), insight ~59, action 64-85, reward ~84, callback ~93.
- Shape-B turn ("then one day") lands at 38-60 % of runtime.
- Pause use: the dread/twist videos used the most pauses (17-19 % of runtime in gaps > 0.25 s) vs ~6-9 % in the comedy videos.
- Resolution/sharpness of references was not measured; `make_preview.sh` upscales a 16:9 crop by ~1.8x (arithmetic, not evidence).

## Hold-out validation (2 videos, predictions written before opening)
Held out: one Shape-A comedy (24 fps) and one Shape-B twist/moral video (60 fps).
- **Held:** narration from 0.00 s and premise by 2.1 / 2.7 s; sentence starts aligned with cuts (78 % vs 27 % chance, 89 % vs 44 %); first shot <= 1.3 s; stops <= 0.6 s after last word; gaps and dead air in range; signature visual by 1.3 / 1.8 s; motion split by creator (28 % and 89 %); captions 1 word (comedy) / full line (twist); Shape-A skeleton and catchphrase at hook, middle and last frame; ending type (callback, moral-reveal).
- **Failed or partly failed (4 of 25):** (1) one video's pace was 216 wpm, below the predicted floor of 232 - fail; the floor was lowered. (2) The Shape-A video had 6.9 cuts/10 s and a 1.5 s median shot, just outside the predicted 7-14 and <= 1.4 s, and its cadence drifted 9 -> 7 -> 6 - fail; ranges were widened and the D2 recommendation softened (part of this may be the ~5 % of true cuts the detector misses). (3) The "cut leads the first word by 50-90 ms" detail failed in the 60-fps video (offset ~0) while sentence alignment held - partial; the rule now says "at or just before". (4) Escalation landed at 28 %, just under the predicted 30 % - partial; the range became 28-45 %.
- **Undecided by design:** whip-blur on the second video was predicted 50/50 and did occur.
