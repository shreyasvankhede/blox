# Step 6 – Reconcile every existing rule with the evidence

n = 11 million-view videos (~4 creators, inferred), **no controls**. "Evidence" = what the videos show; it can support "common among top videos" but never "causes views". R-numbers are from `01-skill-audit.md`. Where the evidence **contradicted** a rule, you instructed me to refine fully from the references (the old skill only explains the process), so the measured value **replaced** the original; the table shows what changed.

| rule | verdict | evidence (videos, numbers) | what changed in the refined copy |
|---|---|---|---|
| R1 story format "In this world…" … moral | **KEEP + extend; ending REPLACED** | Only 1 of 11 follows R1 almost step for step (v09). Two shapes cover all 11 (A comedy ×5, B/C twist/moral ×6). Ending: moral 3/11 (all Shape B), twist 3, callback 4, loop 1 | R1 kept as the long form of Shape B; Shape A added; ending is now by shape (A callback/loop, B twist or moral-reveal) |
| R2 15–18 lines, 110–130 words, ~50 s | **REPLACED** | 136–294 words (median 224), 216–275 wpm (median 260) vs the skill's ~145 wpm; length 30–64 s (median 55) | now 200–240 words, ~250 wpm, 45–60 s, 20–40 sentences; `check_pacing.py` added to measure the real voiceover |
| R3 visible device | **STRENGTHEN** | signature visual on screen by 3.0 s in 10/11 (0.8–2.4 s typical, v02 4.1 s) | "by ~3 s" added; counter device recipe added |
| R4 one map, 3–4 areas | **KEEP, relabel as cost rule** | Shape A: one street/set + interiors; v02/v11 ≈ 8–10 sets in ≤ 47 s. Evidence neither requires nor forbids | wording changed to "cost rule, not evidence rule" |
| R5 approval before spending | **KEEP** (workflow) | not testable from videos | – |
| R6 `*asterisk*` caption pops | **KEEP** | highlighted keywords seen in v09, v11, v02 (red floating word); not counted | – |
| R7 voice, default `am_michael`, `--speed 1.12` | voice **KEEP** (voices not analysed); speed **REPLACED** | see R2 | `--speed` default 1.45 (untested estimate; tune with `check_pacing.py`) |
| R8 gaps 0.30 (+0.12 after . ! ?) | **REPLACED** | median sentence gap 0.22 s (0.15–0.32); dead air 1.7–19.2 %, median 7.9 % vs ~13 % for the original | `--gap` 0.3 → 0.08 (+0.12 after a sentence = ~0.2 s) |
| R9 shot timings anchored on line starts | **STRENGTHEN** | 75–95 % of sentence starts within 0.2 s of a cut vs 27–53 % chance (11/11) | now an explicit rule (E3) |
| R10 asset routes, strip scripts from free models | **KEEP** | engineering, not testable | – |
| R11 distinct clothing colours per character | **KEEP (untested)** | characters in A/B/C look colour-coded, not counted | – |
| R12 six face expressions | **KEEP (untested)** | frames are dominated by exaggerated-face close-ups (contact sheets of v03, v07, v11); no counts | – |
| R13 lighting, grade shifts | **KEEP (untested)** | night grade in v01/v07, daylight in v05/v06; not measured | – |
| R14 shots set their own state | **KEEP** | engineering | – |
| R15 motion is a function of `lt` | **KEEP** | engineering | – |
| R16 frame for the centre 9:16 strip | **KEEP + note** | all references are native 1080×1920; `make_preview.sh` upscales a 16:9 crop ~1.8× (arithmetic from the script) | note recorded in the audit/evidence; no code change |
| R17 cut on the narration | **STRENGTHEN** | see R9; word-level sync is *not* above chance | rule rewritten: sentence starts, not words; lead ~0–0.09 s |
| R18a vary shot size | **KEEP (untested numerically)** | visual impression only | – |
| R18b move camera in almost every shot | **REPLACED** | motion in 71–95 % of shots in 5 videos (all Shape B/C), 19–41 % in 6 others (all 5 Shape A + v09), none between | one style per series: Shape A steady, Shape B moving |
| R19 1–2 shots per line | **REPLACED** | median shot 0.93 s (0.63–1.50); 1.1–3.2 shots per sentence; flat cadence | about one shot per second, ~1.5 per sentence, flat across the video |
| R20 hook = 2 s aerial; "the hook decides everything" | **REPLACED (2 s) + claim STRENGTHENED** | Aerial ≈ 0.6–1.2 s then cut: 5/5 Shape A. Whip-blur start: 5/11, all Shape B/C (v03, v04, v09, v10, v11). Premise in the first sentence 11/11 by 4.3 s | opening contract (E1/E2); aerial ≤ ~1 s; whip-in recipe for Shape B |
| R21a caption chunks 2–3 words, keyword caps | **CHANGED default** | 7/11 show 1–2 words, 1 shows 3–4, 3 show a full line | `--chunk` option; default 3 → 2 |
| R21b captions off if editor captions | **STRENGTHENED** | burned-in captions 11/11 from frame 0 | default ON; opt-out only if the creator captions elsewhere |
| R22 preview in halves, 2–3 passes | **KEEP** | tooling | – |
| R23 hand-off steps | **KEEP** | tooling | – |
| R24 `END_T` = voice + 0.8 s | **REPLACED** | tail after last word 0.0–1.3 s, median 0.1 s | END_T = voice + ~0.2 s (template comment and SKILL.md) |
| R25 music/SFX supplied locally | **KEEP** | speech sits −17 to −20 dB with −20 to −26 dB in pauses → a continuous bed likely [inferred]; not measured | – |
| description (triggering) | **IMPROVE** | audit gaps (format-specific, no platform words, no improve-requests, no negative scope) | rewritten; platforms, formats, improve/script-only requests, "not for long-form" |
| – | **NEW** E1 opening contract; E5 two shapes + series template; E6 running catchphrase; E14 whip-in; E15 originality guard; check_pacing.py; analyze_video.py | see `evidence.md` | added |
| – | **REMOVED** | nothing was removed: no rule had evidence strong enough to justify deleting it | – |

## Values now in force (formerly "decisions")
| topic | original | now | confidence in the *measurement* | what to watch |
|---|---|---|---|---|
| length and speed | 110–130 words, ~145 wpm | 200–240 words, ~250 wpm (216–275) | high | needs punchy writing; Kokoro clarity at ~1.45× untested – run `check_pacing.py` |
| shot length, hook | 1–2 shots/line, 2 s aerial | ~1 shot per second, first shot ≤ 1.3 s | medium-high (cut counts ±10 %) | more shots to build and animate |
| camera | always moving | one style per series (A steady, B moving) | high | none |
| ending | moral line | by shape: A callback/loop, B twist or moral-reveal | medium-high (few creators) | small samples |
| gaps and tail | 0.42 s, +0.8 s | ~0.2 s, +0.2 s | medium (word times ±0.1 s) | less breathing room (except dread beats) |
