# Step 9 – Validation

## (a) Hold-out check (2 videos never used to build the rules)
Predictions were written, hashed and timestamped before the results were opened: `04a-holdout-predictions.md` (sha256 `b7f73f4e…a34d`, 2026-12-02T08:46Z). Held out: **v07** (24 fps, "in this town, absurd rule" comedy) and **v10** (60 fps, "ever since X was a kid" twist/moral).
All numbers below use the same detector as the 9 open videos (v2; see `02-video-analysis.md` §3 for why v1 was replaced after this check exposed a bug).

| # | prediction | v07 result | v10 result |
|---|---|---|---|
| P1 | speech from frame 0; premise in first sentence ≤ 4.4 s | ✔ 0.00 s; ends 2.1 s | ✔ 0.00 s; ends 2.7 s |
| P2 | 232–275 wpm; 136–294 words | ✔ 267 wpm, 268 words | ✘ **216 wpm** (199 words ✔) |
| P3 | 7–14 cuts/10 s; median shot 0.6–1.4 s; flat cadence (≤ 2.5 spread) | ✘ 6.9 cuts/10 s, median 1.50 s, cadence 9.0 → 7.0 → 6.2 | ✔ 11.4, 0.80 s, 12.0 → 10.5 → 11.9 |
| P4 | ≥ 75 % of sentence starts within ±0.2 s of a cut, ≥ 25 pts above chance; cut leads word by 0.05–0.09 s | ✔ 78 % vs 27 % chance; offset −0.05 s | ◐ 89 % vs 44 % ✔; offset 0.00 s ✘ |
| P5 | first shot ≤ 1.3 s | ✔ 1.17 s (aerial) | ✔ 0.07 s |
| P6 | stops ≤ 1.3 s after last word | ✔ 0.6 s | ✔ 0.0 s |
| P7 | signature visual by ≤ 3.0 s | ✔ party crowd 1.3 s, shouted-word face 2.4 s | ✔ athlete-lookalike 1.8 s, translucent skill effect 2.4 s |
| P8 | median sentence gap 0.15–0.32 s; dead air ≤ 19 % | ✔ 0.18 s, 7.2 % | ✔ 0.30 s, 11.0 % |
| P9 | motion share: v07 < 50 %, v10 > 70 % | ✔ 28 % | ✔ 89 % |
| P10 | ending = callback/inversion (v07); reveal or moral (v10) | ✔ last frames show the catchphrase on the narrator | ✔ moral-reveal in the last 3 s |
| P11 | Shape-A skeleton: pivot ≤ 20 %, escalation 30–45 %, catchphrase hook/middle/last | ◐ pivot ✔ (0–3 %), catchphrase ✔✔✔, escalation at **28 %** ✘ | n/a |
| P12 | whip-blur first frame (v07: no; v10: 50/50) | ✔ no (aerial at 0.0 s) | – occurred (blur at 0.0 s) |
| P13 | captions ≤ 2 words (v07); full line (v10) | ✔ one word at a time | ✔ small full line |

**Score: 20 of 25 checks held, 2 partly, 2 failed, 1 undecided by design.** What was weakened because of it (already applied to SKILL.md / evidence.md / check_pacing.py):
1. Speed floor lowered 232 → **216 wpm** (D1 evidence), still 1.5× the skill's default.
2. Cut-rate and shot-length ranges widened to **6.9–13.2 cuts/10 s** and **0.63–1.50 s**; D2 recommendation softened to "adopt the hook part now, the rest only with D1". Caveat: part of v07's low rate may be the ~5 % of true cuts the v2 detector misses, and v07's long party shots are partly one shot with strobing light.
3. "Cut leads the first word by 50–90 ms" reduced to "at or just before the first word" (the sentence alignment itself held 11/11).
4. Shape-A escalation range 30–45 % → **28–45 %**.
Failures cluster in *numbers at the edges*, not in structure: the structural rules (opening contract, sentence-start cuts, signature visual, ending shape, Shape-A skeleton, motion split by creator) all held.

**What this validation can't show:** two videos from the two largest clusters is a weak test of generality to *other creators*; no control videos, so it can't show the rules separate winners from losers.

## (b) Old vs refined on the same task
Task given to each: *"story + shot list for my next episode, idea: a world where everyone can see how many days they have left"* (the example from your README). I produced each output by following the rules of each version; **timings are estimates from an assumed speaking rate, not a Kokoro run** (Kokoro could not be run here). The pacing numbers come from `check_pacing.py` on those estimated timings.

Three versions:
- **OLD** – your skill as attached.
- **REFINED (as shipped)** – new evidence rules applied, but D1–D5 left at their original values because you haven't decided.
- **REFINED + D1, D2, D4, D5 adopted** (D3 kept) – what you get if you accept my recommendations.

### Script and structure
| | OLD | REFINED (as shipped) | REFINED + decisions |
|---|---|---|---|
| shape | single "In this world…" shape | Shape B long form (same shape, labelled) | Shape B |
| first sentence | long premise sentence, ends ~4.9 s (outside the 1.2–4.3 s range → flagged by checker) | premise tightened to a short sentence so it ends ≤ 3 s; floating numbers on screen at frame 0 | same as shipped |
| length | 114 words, 16 lines, est. 52 s at ~131 wpm | 114 words (D1 pending), est. 52 s | **171 words, 28 lines**, est. 46 s at ~222 wpm incl. gaps |
| signature visual | numbers appear when explained | numbers visible by ≤ 1.3 s | numbers visible by ≤ 1.0 s |
| gaps / tail | 0.42 s gaps; END_T +0.8 s | same (D5 pending) | 0.2 s gaps; END_T ≈ +0.2 s |
| ending | moral line | moral line **+ one alternative offered** in the script review | callback/loop ending (numbers start counting up; last frame = first aerial) |
| captions | per preference (default silent) | ON by default | ON, 1–2 words per chunk (`--chunk 2`) |
| pacing report | none | `check_pacing.py` printed and shown to you | same, in range except dead-air artifact* |

\*my estimator inserts 0.2 s gaps, below the checker's 0.25 s dead-air threshold, so "0.0 %" is an artefact of the estimate.

**Checker output on the estimated timings**
| metric | range (11 videos) | OLD | REFINED+decisions |
|---|---|---|---|
| words | 136–294 | 114 ✘ | 171 ✔ |
| words per minute (speech span) | 216–275 | 131 ✘ | 222 ✔ |
| median sentence gap | 0.15–0.32 s | 0.46 s ✘ | 0.22 s ✔ |
| first sentence ends | 1.2–4.3 s | 4.9 s ✘ | 2.9 s ✔ |
| suggested shots | 6.9–13.2 cuts/10 s | 36–68 | 31–60 (47 planned, ≈ 1 s each) |

### OLD script (excerpt of 16 lines) and shot list
> 1 In this world, everyone can see how many *days* they have left. · 2 A number floats above every head. · 3 Most people burn theirs on nothing. · 4 Dan napped through two thousand of his. · 5 Kara spent three hundred waiting in line for shoes. · 6 But Leo never wasted a day. · 7 The others laughed at him. · 8 Why work so hard, they asked. · 9 Leo just smiled and kept counting. · 10 Then the river flooded the town. · 11 Mia's number dropped to one. · 12 Leo ran to her through the water. · 13 He gave her his last *thousand* days. · 14 His number fell to zero. · 15 The whole town watched him fade, smiling. · 16 A life is not counted in days, but in who you spend them on.

| est. time | shot (OLD rules: 1–2 shots per line, aerial hook 0–2 s, camera moves every shot) |
|---|---|
| 0.0–2.0 | aerial descent over the main street (hook recipe) |
| 2.0–4.9 | lateral dolly past 2–3 heads; numbers readable for the first time |
| 5.3–7.4 | close-up of a number, pop |
| 7.8–10.5 | mid group of townsfolk, push-in (line 3) |
| 11.0–13.5 / 13.5–16.5 | Dan asleep (line 4) / Kara in line (line 5) |
| 17.0–… | Leo hero close-up; mockery over-the-shoulder; … |
| 46.5–52.3 | line 16: slow pull-back wide, END_T = voice end + 0.8 s |
about 24 shots in 52 s: median shot ≈ 2.2 s (references: 0.9 s).

### REFINED (as shipped) – differences from OLD
- Line 1 becomes "In this world, everyone sees their days left." (premise ends ≈ 2.8 s) and **the number over every head is visible in the first shot** (0.0–1.3 s aerial), not at 2.0–4.9 s.
- Every sentence start is a cut, 0–0.09 s before the first word; extra cuts inside long sentences.
- Pacing table printed; D1, D2, D5 flagged as pending with the numbers; ending offered twice (moral + loop), you choose in the script review.
- Everything else (114 words, 2.2 s median shot, 0.42 s gaps) stays as in OLD because those are your pending decisions.

### REFINED + decisions: script (28 lines, 171 words) and shot list
> 1 In this world, everyone can see how many days they have left. · 2 A number floats over every head. · 3 Most people treat theirs like pocket change. · 4 Dan napped away two thousand days. · 5 Kara spent three hundred waiting for shoes. · 6 Mr. Pike sold a week for a free sandwich. · 7 But Leo never wasted a single one. · 8 He woke at dawn, worked, and saved. · 9 Everyone laughed at him. · 10 Why bother, they said, you'll run out anyway. · 11 Leo just smiled. · 12 Then one morning, the river rose. · 13 The whole town ran for the hill. · 14 Except Mia. · 15 Her number had dropped to one. · 16 She was stuck on the bridge. · 17 Leo looked at his own number. · 18 Nine thousand days. · 19 He ran straight into the water. · 20 The current dragged at his legs. · 21 Every step cost him a day. · 22 He reached her with a thousand left. · 23 Mia's number began to climb. · 24 He gave her all thousand. · 25 His own number hit zero. · 26 The town went silent. · 27 Then Mia looked up at the sky. · 28 And every number in town started counting up.

| est. time | shot |
|---|---|
| 0.0–0.8 | aerial, numbers over every head already visible; narration starts on frame 0 |
| 0.8–2.9 | cut to a close-up of a number with a pop on "days"; rest of line 1 |
| 3.0–4.3 | line 2: lateral dolly over three heads |
| 4.4–5.8 | line 3: coin-toss gag, mid shot |
| 5.8–7.3 / 7.3–8.8 / 8.8–10.4 | lines 4, 5, 6: one gag shot each (Dan asleep, Kara in line, Mr. Pike with sandwich) |
| 10.4–11.5 | line 7: Leo hero shot |
| … | one cut at every sentence start; ~47 shots for 46 s (≈ 1 s) |
| 40.0–43.0 | lines 25–26: number hits zero, hold on Mia's face |
| 43.0–46.1 | lines 27–28: pull up to the first aerial; numbers tick up; last frame = first frame (loop) |

### What I'd like you to judge
1. **Does the opening of REFINED + decisions grab you more than OLD?** (numbers visible at frame 0, premise by ~3 s)
2. **Is 171 words in ~46 s a pace you can live with?** That is the biggest change (D1) and the one most worth testing on a single episode.
3. **Moral (OLD) vs loop (REFINED) ending**: which do you prefer for this story? (D4)
