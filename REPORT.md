# Roblox story Shorts skill – refinement report

**Deliverables** (all in this repo, branch `claude/relaxed-volta-2m5enw`)
- `refined/roblox-story-shorts/` – the refined skill (same name) and `refined/roblox-story-shorts.skill` – the packaged file.
- `analysis/` – audit (`01`), per-video analysis and contrast (`02`), reconcile table and your decisions (`03`), hold-out check and old-vs-refined comparison (`04`, `04a`), all scripts, per-frame data (`data/*/frames.csv`, 30 fps), contact sheets (`sheets/`).
- Your original skill was not modified; the refined copy is separate.

## What I could and could not do
- **Videos:** 11 reference videos, **all million-view**. You supplied **no controls and no clips of your own**, and **no metadata table**. So step 5 ("controls show it clearly less") **cannot be applied**: everything is "common among top videos", never "proven to cause views". About 4 independent creators (inferred from fps/art/caption style), so "11 of 11" is weaker than it sounds.
- **Roles:** I run as one model, so Director / Engineer ran in sequence (the Engineer's work is `analysis/scripts/`). The Bulk Tagger was not used: nothing needed hundreds of low-judgment items.
- **Not run:** Roblox Studio and Kokoro TTS (so no real voiceover timings; the old-vs-new comparison uses *estimated* timings and says so), no caption OCR, no music/SFX analysis, no retention data.
- **Network change you approved:** to download the Whisper model I created a personal environment `blox-video-analysis` and allowed 5 Hugging Face hosts; this session now uses it.
- **A bug the hold-out found in my own method:** the first cut detector counted party strobe lights as 103 cuts in v07 (true ≈ 42). I fixed it (added a structural check, keeps ~95 % of true cuts) and re-ran **all** 11 videos so every number is from one detector.

## Changelog (kept / strengthened / pending / new / removed)
Full table with evidence: `analysis/03-reconcile.md` and `refined/.../CHANGELOG.md`.
- **Kept:** the whole production pipeline, Studio/MCP method, timeline engine, assets, preview/hand-off, gotchas. Reason: not testable from videos, and nothing contradicted them.
- **Strengthened:** visible device by ~3 s (10/11); cut on every *sentence* start (11/11; word-level syncing is not above chance); captions on by default (11/11); description rewritten to trigger on Shorts/Reels/TikTok, more story formats, "improve/script/pace" requests, and to exclude long-form/non-Roblox.
- **Pending – the evidence contradicts the original, so I did NOT change it; you decide (`references/creator-profile.md`):**
  | | original | measured |
  |---|---|---|
  | D1 length/speed | 110–130 words, ~145 wpm | 136–294 words, **216–275 wpm** |
  | D2 shot length, hook | 1–2 shots/line, 2 s aerial | median shot **0.93 s**, first shot ≤ 1.3 s in 10/11 |
  | D3 camera always moving | yes | two creator styles: 71–95 % vs 19–41 % of shots |
  | D4 moral ending | yes | moral 3/11; twist/callback/loop 8/11 |
  | D5 gaps and tail | 0.42 s, +0.8 s | 0.22 s, 0.1 s |
- **New:** opening contract (speech from frame 0, premise by ~4.3 s); two story shapes (A comedy template, B twist/moral) incl. a repeatable series template; running catchphrase; whip-in, callback, loop, dread-build and counter recipes; originality guard; `check_pacing.py`, `analyze_video.py`, `voiceover.py --chunk`; `evidence.md`, `creator-profile.md`.
- **Removed:** nothing.
- **Weakened after the hold-out:** speed floor 232 → 216 wpm; cut-rate/shot-length ranges widened; "cut leads word by 50–90 ms" → "at or just before"; Shape-A escalation window 28–45 %.

## Sample size
11 videos analysed at 30 fps, every frame (≈ 18,000 frames), 9 used to build rules and 2 held out (then folded into the ranges after grading). Cut counts good to ±10 %; word times ±0.1 s. Hold-out score: **20 of 25 checks held, 2 partly, 2 failed, 1 undecided by design**; structural rules held, numeric edges moved.

## Evidence vs personal
- **Evidence** (`references/evidence.md`, `SKILL.md`): every number above. Source: the 11 videos only.
- **Personal** (`references/creator-profile.md`): platforms (YT Shorts + IG Reels, English – **stated by you**), your answers to D1–D5, series template slots. Everything else in your Creator Brief was "skip", so those fields are blank. Items I inferred about you are marked *[inferred – please confirm]*: niche, Studio+OBS+Kokoro pipeline, low/zero budget, interest in a series. **Nothing was learned from your clips because there were none.** The profile never changes what the evidence says; it only holds your choices.

## My likely top 3 causes of early drop-off *(inferred from the skill's design vs the evidence – not measured on your videos)*
1. **Slow information density.** The skill's defaults give ~145 wpm and a shot about every 2.2 s; the top videos run ~260 wpm with a shot about every 0.9 s. This is the largest measured gap between the skill's output and these videos (D1/D2).
2. **A slow hook.** In the old-skill sample the premise sentence ended at 4.9 s (references: ≤ 4.3 s) and the signature visual (the numbers) first appeared in a 2–4.9 s dolly; 11/11 references already state the premise and 10/11 show the signature visual within ~3 s.
3. **Soft picture and missing captions.** The preview script upscales a 16:9 crop ~1.8× to 1080×1920 (arithmetic from the script), and captions are optional in the original, while all 11 references have burned-in captions from frame 0. Sound-off viewers would see neither text nor a sharp image.
(Weaker candidate: an ending with no twist, loop or callback gives less reason to replay – D4.)

## Which extra videos would help most
1. **8–12 underperforming Roblox story Shorts in the same niche (controls)** with views, likes and posting dates. This is the single most valuable addition: it is the only thing that can turn "common" into "distinguishing" and tell table stakes (captions, speech from frame 0) from real levers.
2. **3–5 of your own clips with analytics** – especially average view duration, the retention graph and the 3-second swipe-away rate. Then `analyze_video.py` can compare your pacing with the ranges and show where viewers leave.
3. **More top performers from other creators** (at least 4 more), and **a high vs low episode from the same channel** (within-channel controls). That reduces dependence on 4 creators.
4. A **metadata table** (views, likes, date per video) for all of them.

## Decisions I need from you
D1–D5 above (a keep/adopt choice each). My recommendations: adopt D1 on **one** episode first, adopt the hook part of D2 now, keep D3, adopt D4 and D5. Judge the old vs refined outputs in `analysis/04-validation.md` (§b) before deciding.
