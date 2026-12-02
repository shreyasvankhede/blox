# Step 1 – Audit of the attached skill (before any edit)

Skill: `roblox-story-shorts` · 12 files, ~1,030 lines. Read in full: SKILL.md, README.md, PROMPT.md, references/{gotchas,shot-recipes}.md, scripts/{voiceover.py, vo_common.py, crop_faces.sh, make_preview.sh}, assets/{CastKit,DrawFace,Cinematic.template}.lua.

## What it does
End-to-end production of a ~50 s, 9:16 narrated Roblox story: write script → free local TTS (Kokoro) + Whisper word timings → gather assets (ForgeGUI or free Roblox assets) → build world/cast in Roblox Studio through the Studio MCP → a **deterministic timeline** (everything is a pure function of voiceover time `t`) → preview in halves → user records one take in OBS and finishes in an editor.

## Structure
`SKILL.md` (7 phases, ~120 lines) is the orchestrator. `references/` holds Studio traps and shot recipes. `assets/` is the Luau engine (engine + CastKit + DrawFace). `scripts/` is voice + preview tooling. `README.md` and `PROMPT.md` repeat the pipeline for humans / for use without the skill.

**~85 % of the skill is production mechanics (Studio, MCP, assets). ~15 % is "what makes the video perform".** That ratio is the main finding of the audit: the skill is strong on *how to build* and thin on *what to build*.

## Every rule / instruction in SKILL.md (R-numbers are used in the reconcile table)
| # | Rule |
|---|---|
| R1 | Story format: "In this world, [everyone has X]" → one rule/cost → others waste it, funny/fast → one person different, mocked → high-stakes moment → sacrifice/twist → one-line moral echoing the opening |
| R2 | 15–18 short narration lines, 110–130 words, ~50 s |
| R3 | Give the world a visible device (number over heads, glowing mark, timer) used as the visual thread |
| R4 | One map, 3–4 areas (cost control) |
| R5 | Show script + asset list and get a yes before spending credits |
| R6 | `*asterisk*` 1–2 words per line for caption pop |
| R7 | Voice: free local Kokoro, default `am_michael`, `--speed 1.12`, total 45–55 s |
| R8 | Natural pauses between lines (`--gap 0.3` + 0.12 after . ! ?) |
| R9 | Shot timings anchored on line start times from `vo_timing.json` |
| R10 | Asset routes A (Forge) / B (free); delete scripts from free models; one art style |
| R11 | Distinct clothing colours per main character so viewers can track who is who |
| R12 | Faces: 6 expressions (laugh, scared, determined, smile, sad, shocked) |
| R13 | Build in small chunks; verify with screenshots; golden-hour lighting, grade shifts for sad beat |
| R14 | Every shot sets all its own state in `enter` (independent shots) |
| R15 | Every motion is a function of `lt` (shot-local time) |
| R16 | Frame for the centre 9:16 strip of a 16:9 viewport; subject on look-at point |
| R17 | Cut on the narration: line starts = shot starts; land visual beat on the stressed word |
| R18 | Vary shot size (aerial → mid → close-up); **move the camera in almost every shot**; shake only on impacts |
| R19 | Plan 1–2 shots per narration line in `shots.md` |
| R20 | Hook = aerial establishing 0–2 s (recipe), "the hook decides everything" |
| R21 | Captions 2–3 word chunks, marked words in CAPS (yellow); captions off at hand-off "if the user captions in their editor" |
| R22 | Preview in halves (30 s recorder cap, ~10 fps); 2–3 polish passes |
| R23 | Hand-off: Countdown 5 s, black→first shot = t=0, crop centre 9:16, add vo.mp3 + music + SFX in editor |
| R24 | `END_T` = voice length + ~0.8 s |
| R25 | Music/SFX are local files the user supplies (free libraries) |

## Gaps
1. **Performance levers are almost absent.** No guidance on narration speed (only a TTS default), cut density, first-shot length, caption size/style, ending type, loops, CTA, title/hashtags, or per-platform behaviour (Shorts vs Reels).
2. **"The hook decides everything" is asserted, not specified.** The only hook instruction is a sentence template and a 2 s aerial.
3. **Every numeric target is unsourced** (110–130 words, 50 s, 0.3 s gaps, 1–2 shots/line, 3–4 areas). None cites a measurement.
4. **One story format only.** The description even names it ("In this world, everyone..."), which makes the skill under-trigger for other story shapes.
5. **No feedback loop.** Nothing measures the *output* (pacing, cut rate) against anything, and nothing uses analytics.
6. **Personalisation is missing.** Nothing about the creator's channel, voice, platform, budget or limits; ForgeGUI-vs-free is the only branch.
7. **Quality risk (arithmetic, not video evidence):** `make_preview.sh` crops a 16:9 frame to 9:16 then scales to 1080×1920, so a 1920×1080 take is upscaled ~1.78×. Neither SKILL.md nor gotchas.md mentions recording at higher resolution.

## Vague or contradictory instructions
- "~50 s" vs "45–55 s" vs "110–130 words" vs "`--speed 1.12`": four targets for one quantity, with no stated relationship between them. 110–130 words in ~50 s is 2.2–2.6 words/s *before* gaps (≈130–155 wpm), so the skill's own numbers imply a slow read. I could not run Kokoro here (model not fetched), so I did not measure what the TTS actually produces; `check_pacing.py` is the new tool that measures it on the first real run.
- `voiceover.py` docstring shows `--speed 1.05`, SKILL.md says the default is 1.12 (code default is 1.12; docstring example is just stale).
- R21 says "off if they caption in their editor" but nothing in the pipeline produces captions outside the Roblox engine, so "off" silently means "the creator must build captions by hand".
- R18 "move the camera in almost every shot" vs R15's insistence on `enter`-only state: fine, but nothing says what to do for shots that should be static.

## Repetition
Pipeline is stated three times (SKILL.md, README.md, PROMPT.md). Face/DrawFace and voice-install details are repeated in SKILL.md and gotchas.md. Not harmful, but edits must be mirrored (PROMPT.md and README.md were left as-is in the refined copy except where a rule changed).

## Description / triggering
Current description (≈700 chars) is well-formed, names the tools and gives a good trigger tail ("even if they don't say 'skill'"). Weaknesses:
- Names one format ("In this world, everyone...") – misses "In this town…", "Ever since X was a kid…", "storytime", "revenge story".
- No platform words (YouTube Shorts, Instagram Reels, TikTok) – the exact places the user posts.
- Doesn't trigger on *improvement* requests ("fix my hook", "why do my Roblox shorts get no views", "write the script/shot list only").
- Doesn't say when **not** to use it (non-Roblox animation, long-form).
