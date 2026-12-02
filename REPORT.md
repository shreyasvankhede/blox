# Roblox story Shorts skill – refinement report

**Deliverables** (this repo, branch `claude/relaxed-volta-2m5enw`)
- `refined/roblox-story-shorts/` – the refined skill (same name); `refined/roblox-story-shorts.skill` – the packaged file.
- `analysis/` – audit (`01`), per-video analysis and contrast (`02`), rule-by-rule reconcile (`03`), hold-out check and old-vs-refined comparison (`04`, `04a`), scripts, 30 fps per-frame data, contact sheets.
- Your original skill was not modified; the refined copy is separate.

## How I used the old skill
As you instructed: **only to understand the process** (Studio MCP pipeline, timeline engine, tools). Every performance value (length, speed, shot length, hook, camera, ending, gaps, captions) is now **replaced by what the 11 references measure**. Nothing contradicted is left "pending".

## What I could and could not do
- **Videos:** 11, all million-view. No controls, no clips of yours, no metadata. So every finding is "common among top videos", never "proven to cause views". About 4 creators (inferred), so "11 of 11" is weaker than it sounds.
- **Roles:** one model, so Director then Engineer in sequence; Bulk Tagger unused.
- **Not run:** Roblox Studio, Kokoro (so `--speed 1.45` is an **untested estimate**; old-vs-new comparison uses estimated timings), caption OCR, music analysis, retention data.
- **Network change you approved:** personal environment `blox-video-analysis` with Hugging Face hosts for the Whisper model.
- **A bug the hold-out exposed in my method:** the first cut detector counted strobe lights as 103 cuts in v07 (true ≈ 42). Fixed and re-ran all 11 videos.

## Changelog (full: `refined/.../CHANGELOG.md`, `analysis/03-reconcile.md`)
- **Kept:** pipeline, Studio/MCP method, timeline engine, assets, preview/hand-off, gotchas (not testable from video; nothing contradicted them).
- **Replaced by measured values:**
  | | original | now |
  |---|---|---|
  | length / speed | 110–130 words, ~145 wpm | 200–240 words, ~250 wpm (refs 216–275), 45–60 s, 20–40 sentences |
  | shots / hook | 1–2 per line, 2 s aerial | ~1 shot per second, cut at every sentence start, first shot ≤ 1.3 s |
  | camera | always moving | one style per series: Shape A steady, Shape B moving |
  | ending | one-line moral | A: callback/loop; B: twist or moral-reveal; no outro |
  | gaps / tail | 0.42 s, +0.8 s | ~0.2 s, +0.2 s |
  | captions | optional | on by default, 2-word chunks |
- **Strengthened:** visible device by ~3 s (10/11); sentence-start cuts (11/11); captions (11/11); description rewritten (platforms, more formats, improve/script requests, not long-form).
- **New:** opening contract; two story shapes + series template; running catchphrase; whip-in, callback, loop, dread, counter recipes; originality guard; `check_pacing.py`, `analyze_video.py`, `--chunk`; `evidence.md`, `creator-profile.md`.
- **Removed:** nothing. **Weakened after hold-out:** speed floor 232 → 216 wpm, cut-rate ranges widened, word-level sync → sentence-level, escalation window 28–45 %.

## Sample size
11 videos, every frame at 30 fps (~18,000 frames); 9 built the rules, 2 held out then folded in. Cut counts ±10 %; word times ±0.1 s. Hold-out: **20/25 held, 2 partial, 2 failed, 1 undecided by design**.

## Evidence vs personal
- **Evidence** (`evidence.md`, `SKILL.md`): all numbers; source is the 11 videos only.
- **Personal** (`creator-profile.md`): platforms (YT Shorts + IG Reels, English – stated). Everything else was blank; guesses are marked *[inferred – please confirm]*. Nothing was learned from your clips (none supplied).

## Likely top 3 early drop-off causes *(inferred, not measured on your videos)*
1. **Slow information density** – old defaults ≈145 wpm, shot every ~2.2 s vs ~260 wpm and ~0.9 s in the references.
2. **Slow hook** – old sample's premise ended at 4.9 s (refs ≤ 4.3 s); the device first showed in a 2–4.9 s dolly.
3. **Soft picture / missing captions** – preview upscales a 16:9 crop ~1.8×; captions were optional while 11/11 references have them from frame 0.

## Extra videos that would help most
1. 8–12 **underperforming** Roblox story Shorts in the same niche (controls) with views/likes/dates – the only way to separate table stakes from real levers.
2. 3–5 **of your own clips with analytics** (average view duration, retention graph, 3-second swipe-away).
3. 4+ more top performers from other creators, and a high vs low episode from one channel.
4. A metadata table for all videos.

## Please judge
`analysis/04-validation.md` §b shows old vs refined on the same idea. Biggest bet to test on one episode: ~250 wpm pacing.
