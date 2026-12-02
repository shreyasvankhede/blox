# Changelog - evidence-refined version

Base: the attached `roblox-story-shorts` skill (name unchanged). Evidence: 11 million-view Roblox story Shorts (about 4 creators, no underperforming controls) measured at 30 fps, 2 held out and checked. Details: `references/evidence.md`.

## Approach
The original skill was used only to understand the production process. Every performance value was replaced by the measured one (the creator asked for a full refinement from the references). Evidence: `references/evidence.md`.

## Kept (unchanged)
Pipeline phases, Studio/MCP method, asset routes A/B, deterministic timeline engine, CastKit/DrawFace/Cinematic template, preview and hand-off steps, `gotchas.md`, `make_preview.sh`, `crop_faces.sh`. Reason: production mechanics are not testable from videos and nothing contradicted them.

## Replaced by measured values (the original value is gone)
- **Length and speed:** 110-130 words / ~145 wpm -> 200-240 words / ~250 wpm (216-275), 45-60 s, 20-40 sentences. `voiceover.py --speed` default 1.12 -> 1.45 (untested estimate; measure with `check_pacing.py`).
- **Shots and hook:** 1-2 shots per line, 2 s aerial -> about one shot per second, flat cadence, first shot <= 1.3 s; aerial <= ~1 s (Shape A) or whip-in (Shape B).
- **Camera:** "move almost every shot" -> one style per series: Shape A steady, Shape B moving.
- **Ending:** single one-line moral -> by shape: A callback/loop, B twist or moral-reveal; no outro.
- **Gaps and tail:** 0.30 + 0.12 s gaps (`--gap` 0.3 -> 0.08 + 0.12 after sentences), END_T +0.8 s -> +0.2 s.
- **Captions:** optional -> on by default; `--chunk` default 3 -> 2 (1-3 selectable).
- **PROMPT.md** updated to match.

## Strengthened
Device on screen by ~3 s (10/11); a cut at every sentence start (11/11; word-level syncing is not above chance); description rewritten to trigger on Shorts/Reels/TikTok, more story formats and "improve/script/pace" requests.

## New
Opening contract (speech from frame 0, premise by ~4.3 s); two story shapes (A comedy series template, B twist/moral); running catchphrase; recipes (whip-in, signature visual, callback, loop, dread build, counter device); originality guard; `scripts/check_pacing.py`, `scripts/analyze_video.py`; `references/evidence.md`, `references/creator-profile.md`.

## Removed
Nothing. (The old numeric values were replaced, not left as options.)

## Weakened after the hold-out check
Speed floor 232 -> 216 wpm; cut-rate and shot-length ranges widened (6.9-13.2 cuts/10 s; 0.63-1.50 s); "cut leads the first word by 50-90 ms" -> "at or just before"; Shape-A escalation window 30-45 % -> 28-45 %.

## Not done / could not be run
Kokoro and Roblox Studio were not run (no real voiceover timing; `--speed 1.45` is an estimate; the whip-in was not tested in Studio). No retention data or own clips existed to test the rules against. No underperforming controls were supplied.
