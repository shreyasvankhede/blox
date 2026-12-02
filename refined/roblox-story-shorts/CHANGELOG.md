# Changelog - evidence-refined version

Base: the attached `roblox-story-shorts` skill (name unchanged). Evidence: 11 million-view Roblox story Shorts (about 4 creators, no underperforming controls) measured at 30 fps, 2 held out and checked. Details: `references/evidence.md`.

## Kept (unchanged)
Pipeline phases, Studio/MCP method, asset routes A/B, deterministic timeline engine, CastKit/DrawFace/Cinematic template, preview and hand-off steps, `gotchas.md`, `make_preview.sh`, `crop_faces.sh`. Reason: production mechanics are not testable from videos and nothing contradicted them.

## Strengthened (evidence supports, rule made more specific)
- Visible device -> must be on screen by ~3 s (10 of 11).
- Cut on the narration -> every *sentence* start is a cut, at or just before the first word (11 of 11; word-level syncing is not above chance).
- Captions default ON (11 of 11); opt-out kept.
- Description rewritten to trigger on platforms (Shorts/Reels/TikTok), more story formats, and "improve/script/pace" requests; says when not to use it.

## Pending - the evidence contradicts the original value; original stays until you decide (`creator-profile.md`)
D1 length and speed (110-130 words/~145 wpm vs 136-294 words/216-275 wpm) · D2 shot length and 2 s aerial hook (vs median shot 0.9 s, first shot <= 1.3 s) · D3 "move the camera almost every shot" (vs a two-creator split) · D4 moral ending (vs twist/callback/loop in 8 of 11) · D5 line gaps and end tail (0.42 s / +0.8 s vs 0.22 s / 0.1 s).

## New
- Opening contract (speech from frame 0, premise in the first sentence by ~4.3 s).
- Two story shapes (A first-person comedy template, B third-person twist/moral) and a running-catchphrase pattern.
- Recipes: whip-in hook (untested in Studio), signature visual by 3 s, running-gag callback, loop ending, dread build, counter device.
- Originality guard (3 of 11 references used real-person likeness or anime auras; do not copy).
- `scripts/check_pacing.py` (compare a voiceover with the measured ranges), `scripts/analyze_video.py` (frame-level analysis of any video), `voiceover.py --chunk 1|2|3`.
- `references/evidence.md`, `references/creator-profile.md`.

## Removed
Nothing.

## Weakened after the hold-out check
Speed floor 232 -> 216 wpm; cut-rate and shot-length ranges widened (6.9-13.2 cuts/10 s; 0.63-1.50 s); "cut leads the first word by 50-90 ms" -> "at or just before"; Shape-A escalation window 30-45 % -> 28-45 %.

## Not done / could not be run
Kokoro and Roblox Studio were not run (so no real voiceover timing and no Studio test of the whip-in). No retention data or own clips existed to test the rules against.
