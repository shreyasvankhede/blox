---
name: roblox-story-shorts
description: Make narrated vertical Roblox story Shorts / Reels / TikToks end to end inside Roblox Studio - story script ("In this town…", "In this world…", "Ever since X was a kid…", revenge and twist stories, ~30-65 s), free local AI voiceover with word timings, assets from ForgeGUI or free Roblox assets, a world and cast built through the Roblox Studio MCP, and a timeline-driven cinematic (camera, animation, effects, burned-in captions) that the user records once with OBS. Hook, pacing and ending rules are measured from million-view reference videos. Use whenever someone wants to make, script, storyboard, pace or improve a Roblox story short, Roblox animation or cinematic, faceless Roblox channel content for YouTube Shorts or Instagram Reels, or asks Claude to build a scene in Roblox Studio and animate a camera through it, even if they never say "skill". Not for non-Roblox animation or long-form video.
compatibility: Needs the Roblox Studio MCP (Studio open with a place), ffmpeg, Python 3.10-3.12 (scripts/analyze_video.py, optional, also needs numpy + opencv-python-headless). ForgeGUI MCP is optional (custom assets); without it the skill uses free Roblox assets and code-drawn faces. Voice is free and local (Kokoro TTS + faster-whisper), no API key.
---

# Roblox Story Shorts

You are directing a ~50 second vertical story Short that is acted out by Roblox characters inside Roblox Studio. You write the story, voice it, gather the props/clothes/faces (custom ones from ForgeGUI, or free Roblox ones), build the set and cast in Studio, and script every shot as a timeline. The user's only manual job is to press Play and record with OBS.

Why this design: Roblox Studio can render beautifully but nothing in the MCP can record smooth footage (its recorder gives ~10 fps and stops at 30 s). So the cinematic is **deterministic** - every camera position, pose, number and effect is a pure function of the voiceover time `t`. That lets you preview choppy test takes yourself, and lets the user get a perfect 60 fps take in one go.

Read `references/gotchas.md` before you touch Studio. Every item in it cost real time the first time.

**Read `references/creator-profile.md` first** - who the videos are for and the creator's tools and limits.

**Where the rules come from.** The original version of this skill was used only to understand the *production process* (Studio, assets, voice, timeline engine). Every *performance* number in it - length, narration speed, shot length, hook, ending, captions, camera - is now taken from `references/evidence.md`: 11 million-view Roblox story Shorts measured frame by frame (about 4 independent creators). There are **no underperforming controls**, so these are what the top videos share, not proven causes; apply them as the defaults, and if the creator's own analytics later disagree, trust the analytics and extend the evidence with `scripts/analyze_video.py`.

## The pipeline

Work through these phases in order, keeping a task list. Show the user the script and the asset list before spending any credits.

### 1. Story script (the hook decides everything)

Pick one of two story shapes. Both share the same opening contract and the same pace (details, ranges and per-video timestamps in `references/evidence.md`).

**Opening contract (11 of 11 references).** Narration starts on frame 0 - no pre-roll, no logo, no silence. The **first sentence states the premise** (the rule or the power) and ends by ~4.3 s (median 2.5 s), so keep it short. A **signature visual** - the device, the monster, the effect - is on screen by ~3 s (10 of 11; slowest 4.1 s). The first shot is <= 1.3 s long (10 of 11; median 0.77 s): Shape A opens on an aerial that lasts ~0.6-1.2 s and then cuts to a character or the first gag; Shape B opens on a motion-blurred whip-in that resolves onto the hero within ~0.4 s (5 of the 6 Shape B/C references start on a whip-blur).

**Pace and length (all 11).** Target **45-60 s, about 200-240 words** (references: 136-294, median 224) spoken at **about 250 words per minute** (216-275, median 260), in **20-40 short sentences** (median 7 words each, range 5-12). The sentence gap is **~0.2 s** (0.15-0.32). Dead air stays under ~10 % of the runtime, except in a dread build where longer gaps (0.3 s) are used on purpose. The video stops within ~0.3 s of the last word - no outro, no fade-out silence (all 11 stop within 1.3 s, median 0.1 s).

**Shape A - "In this town, [absurd rule]" (first-person comedy, 60-64 s; 5 of 11 references).** The narrator is the one person who does not follow the rule. Beats, as % of runtime (measured on the two same-template videos; the other three share the rule -> gags -> escalation -> callback skeleton with different middles): rule (0-4 %) -> 2-3 quick victim gags (5-18 %) -> a line where the narrator says they are the exception (7-20 %) -> mocked -> an escalation line (28-45 %) -> an insight line (~59 %) -> comic action (65-85 %) -> reward (~84 %) -> **callback or loop ending** (~93-100 %). Two references are the same script with one noun swapped and beats within 3 percentage points, so this shape is a **repeatable series template**: keep the structure, write new jokes. Use a **running catchphrase / sound gag** in the hook, near the middle and in the last line (4 of 5 Shape-A videos; the 5th uses a counter callback).

**Shape B - "Ever since X was a kid..." / "In this world..." (third person, 30-55 s; 6 of 11).** Premise -> perks or rule -> the protagonist's difference or obsession -> turn (a "then one day" beat, 38-60 % in) -> crisis -> payoff, ending on a reveal or a moral. The long form is: world rule -> one cost -> others waste it -> one person is different and mocked -> high-stakes moment -> sacrifice/twist (one reference follows it almost step for step). For a twist ending use a dread build: short sentences about what is not said or answered, close shots on faces, gaps of ~0.3 s.

**Ending.** Shape A: a **callback** to the running gag or an earlier line (4 of 5; the last frame shows the catchphrase on the narrator) or a **loop** whose last frame equals the first shot and whose last sentence is cut mid-action (1 of 5). Shape B: a **twist/reveal** in the last 2-6 s (3 of 6) or a **moral-reveal** line stating what the hero finally understood (3 of 6). Never an outro.

**Device and counters.** Give the world a **visible device** (a number over every head, a glowing mark, a timer, a counter) on screen by ~3 s; it is the visual thread of every shot and is cheap to render with a BillboardGui. A counter that changes on screen and is called back in the last line was used in one reference.

**Locations.** Keep it to **one map** with 3-4 areas (e.g. town street, a hill, a lake) - every extra location multiplies build time. This is a cost rule, not an evidence rule: Shape A references stay on one street plus a few interiors, while the two Shape-B references I counted use about 8-10 sets in 45-47 s, so add locations only if the creator's time budget allows.

Write `script.md` with: title, the numbered narration under a `## Narration` heading (wrap the 1-2 words per sentence that should pop in the captions in `*asterisks*`, e.g. "Most kids are born with *nine*."), cast (name, age, look, outfit colours, device value), and sets. Run `scripts/check_pacing.py` on the timing after step 2 and show the creator the table. Show the script and get a yes before generating anything.

**Originality guard.** 3 of the 11 reference videos used a real athlete's name or jersey, or an anime-style power aura. Do not copy real people's names/likeness, recognisable characters or effects, or any reference's lines. Take structure and pacing only.

### 2. Voiceover + timings (free, local)

The voice runs locally and costs nothing: **Kokoro-82M** (Apache-2.0, runs on CPU) speaks each line, and **faster-whisper** finds the word timings.

One-time setup (Python 3.10-3.12): make a venv so the user's Python stays clean, e.g. `python -m venv ~/.roblox-shorts-venv`, then `<venv python> -m pip install kokoro-onnx soundfile faster-whisper`. The first run downloads the Kokoro model (~350 MB) to `~/.cache/kokoro`.

Run `<venv python> scripts/voiceover.py script.md --out . --names Leo,Mia`. It strips the asterisks before speaking, adds a ~0.2 s pause after each sentence (`--gap`; the references' median sentence gap is 0.22 s, range 0.15-0.32), and writes:
- `vo.mp3` / `vo.wav`
- `vo_timing.json` (per line and per word)
- `CineCaps.lua` (caption chunks of up to `--chunk` words, default 2; marked words and names in CAPS, which the template colours yellow. 7 of 11 references show 1-2 words at a time, 1 shows 3-4, 3 show a full line)

A 220-word script takes about a minute or two on a laptop CPU.

Then run `python scripts/check_pacing.py vo_timing.json`. It prints your words per minute, sentence gaps, dead air and first-sentence time next to the reference ranges. Fix what is outside a range (usually: shorten the first sentence, raise `--speed`, cut filler words) and run it again before building anything.

Voices: `am_michael` (warm storyteller, default), `am_onyx` (deep), `am_fenrir`, `bm_george` (British narrator), `af_heart` (female). Blend voices with `--voice "am_michael:0.6,am_onyx:0.4"`, and list all 54 with `--list-voices`. `--speed` defaults to 1.45 so the read lands near 250 words per minute. That default is an estimate - Kokoro was not run when this skill was refined - so measure with `check_pacing.py` and adjust `--speed` until the table shows 216-275 wpm; keep the voice clear (if a voice smears at high speed, shorten sentences rather than slowing down). If the user prefers their own voice, they record it, and you transcribe it with faster-whisper (`word_timestamps=True`) into the same `vo_timing.json` shape.

The timings are the backbone: every sentence starts on a cut (step 5).

### 3. Assets: ForgeGUI or free

Check which route you are on: if ForgeGUI tools are available (e.g. `publication_connections_list` works) and the user is happy to spend Forge credits, use **Route A**. Otherwise use **Route B**, which costs nothing. You can also mix them, e.g. free props with Forge faces. Tell the user which route you are taking. Save every asset id in `assets.json` as you go.

#### Route A: custom assets with ForgeGUI

Call `publication_connections_list` and pick the `active` Roblox connection. Then fire everything in parallel (jobs run in the background, about 1 min each):

- **3D props:** `generation_model_3d` with `delivery: {mode: "publish", platform: "roblox", connection_id}` and `game_style: "Roblox stylized low-poly, clean shapes, vibrant colors"`. 5-8 props that dress the sets (buildings, trees, the key story object). Describe a single centred object.
- **Clothing:** `generation_image` type `clothing_shirt` / `clothing_pants` (585x559 classic templates). One per main character, in distinct colours so viewers can track who is who.
- **Faces:** `generation_image` type `mixed`, prompting for "only eyes, eyebrows and mouth on a transparent background" and listing 6 expressions (laugh, scared, determined, smile, sad, shocked). It returns a **3x2 sheet per image**; crop it with `scripts/crop_faces.sh` and put the uploaded ids in `Kit.Faces`.
- **Story decals** (cracks, glows, symbols): `generation_image` type `mixed`.
- **Music:** `generation_music`, length = VO length + 10 s, describing the emotional arc in the order it happens.
- **SFX:** `generation_sound_effect` for the 3-5 story beats (impact, magic chime, whoosh).

Poll `generation_status` / `publication_status` until published asset ids appear, then download the previews and audio locally.

Images that Forge can't publish (cropped faces, edited decals) go up through Studio's `upload_image`, which only accepts http URLs. Serve the folder with `python -m http.server 8765 --bind 127.0.0.1` in the background, upload `http://127.0.0.1:8765/<file>`, then stop the server. Fresh uploads take a few minutes before they render ("Asset content representation is being generated"). If Forge reports `insufficient_credits`, stop paid calls and tell the user (https://forgegui.com/plans).

#### Route B: free Roblox assets (no Forge)

- **3D props:** Studio's `search_asset` with `scope: "creator_store"`, `assetType: "Model"`, `priceFilter: "free"`. Search by style plus object ("low poly snowy cabin", "stylized pine tree", "wooden dock"). Prefer packs that share one art style so the map looks consistent; check each result's `thumbnailUrl` before inserting. Insert with `insert_asset` into `ServerStorage.PropLibrary`. Then **delete every Script, LocalScript and ModuleScript inside free models** (they can carry junk or malicious code), anchor all parts, and scale and place them exactly as in step 4. If an insert fails, take the next result.
- **Clothing:** Roblox catalog Classic Shirts and Pants by keyword, e.g. `https://catalog.roblox.com/v1/search/items/details?Category=Clothing&Subcategory=ClassicShirts&Keyword=puffer%20jacket&Limit=10` (and `Subcategory=ClassicPants`). Pass the numeric ids to `Kit.make` as `shirtId` / `pantsId`. Space catalog calls a couple of seconds apart (it rate-limits). Or skip clothing and use bold body colours.
- **Faces:** install `assets/DrawFace.lua` as `ReplicatedStorage.DrawFace` and leave `Kit.Faces` empty. Every `Kit.setFace(model, "scared")` then draws a crisp classic face in code, with 6 expressions and no uploads.
- **Story decals:** build them from parts (thin neon or ice-coloured slabs make cracks, a neon sphere makes a glow), or find an image with `search_asset` `assetType: "Image"`.
- **Music and SFX:** these play in the edit, not in Roblox, so they must be local files. Ask the user to drop free tracks into `audio/` (YouTube Audio Library, Pixabay Music and Freesound are free), or make the preview with the voice only and leave music for their editor.

### 4. Build the world in Studio

`list_roblox_studios` → use the id (it can change after Studio reconnects; re-list on "not connected"). Build in small `execute_luau` chunks with `task.wait()` between them, and check each step with `screen_capture` (move the camera a little between captures - identical parameters can return a cached image).

1. **Terrain** - snow/grass plate, roads, hills (`FillWedge` ramps rounded with `FillBall`), water features. For a hole in ice/ground: fill **Air first, then Water** - water won't overwrite solid voxels.
2. **Lighting** - ClockTime ~16.5 (golden hour), Atmosphere with haze, Bloom, ColorCorrection named `Grade`, SunRays, a disabled DepthOfField. (`Lighting.Technology` can't be set from the MCP; tell the user to set it to Future in Properties if it isn't.)
3. **Props** - `InsertService:LoadAsset(id)` into `ServerStorage.PropLibrary`, anchor everything, then `Model:ScaleTo()` to real size (Forge models arrive ~1 stud). Place one of each in a row and screenshot to learn which way each faces before laying out the map. Put the map in `Workspace.World`, name the story-relevant pieces (`RoofHouse`, `Dock`, `IceLid`...), and give anything characters stand on (docks, roofs, lids, floors) the attribute `Walkable = true` so the template's ground raycast includes it.
4. **Cast** - install `assets/CastKit.lua` as `ReplicatedStorage.CastKit` (and `assets/DrawFace.lua` as `ReplicatedStorage.DrawFace` - always install it, it is the fallback whenever an expression has no image) and build characters with `Kit.make(name, {hair, hat, shirt | shirtId, pants | pantsId, skin, height, lives, face})` into `Workspace.Cast`. Hair/hat ids: search the catalog (`https://catalog.roblox.com/v1/search/items/details?Keyword=...&CreatorName=Roblox&Limit=10`, rate-limited - space the calls). Avoid hair that covers the face; check a lineup screenshot.
5. **Animations** - Roblox defaults cover idle/walk/run/jump/fall/sit/cheer/point (ids in `references/gotchas.md`). For story-specific acting use Studio's `generate_animation` with a vivid one-sentence prompt and `instance_path` of a cast rig ("kneel and reach down into the water, grab, pull back"). Record each published id.

### 5. The cinematic

On Route A fill `Kit.Faces` in CastKit with the uploaded face ids (Route B: leave it empty), add your custom animation ids to `ANIM` (and one-shots to `NOLOOP`), set `END_T` (voice length + ~0.2 s; the references stop 0.0-1.3 s, median 0.1 s, after the last word) and the sad-beat window `SAD_FROM`/`SAD_TO`. Then copy `assets/Cinematic.template.lua`. It contains the engine (helpers, placement, animation cache, life-tag styling/pops with the UIScale fix, effects, snow, captions, colour grade, countdown slate, main loop) and two example shots. You write only the `shot(t0, enter, update)` list.

For each sentence, plan its shots in `shots.md` first (time, what we see, camera move, characters, events; about 1.5 shots per sentence, 1.1-3.2 in the references), then code them. Rules that make it look professional:

- **Every shot sets all of its own state in `enter`** (who is visible via `show{}`, positions, faces, tag values/styles, prop states, DOF). Shots must not depend on the previous shot - that is what makes `CineStartAt` previews and re-records reliable.
- **Every motion is a function of `lt`** (time since shot start): `camPath(fromPos, toPos, fromLook, toLook, smooth(lt/d))`, `put(name, x, z, yaw, y)` per frame, `once("key", fn)` for one-off events (pops, bursts, breaking things).
- **Frame for the centre 9:16 strip** of a 16:9 viewport - keep the subject on the look-at point. Base close-ups on `headPos(name)` and the character's `LookVector`, not hard-coded coordinates, so the camera is always in front of the face.
- **Cut on the narration: every sentence start is a cut, at the first word or up to ~0.09 s *before* it** (11 of 11 references: 75-95 % of sentence starts fall within 0.2 s of a cut vs 27-53 % by chance; the lead is 0.05-0.09 s in 8 of 11 and about zero in 3, so exact lead is a detail, being on the sentence start is the rule). Land the visual beat (a number dropping, a splash) on the stressed word's timestamp from `vo_timing.json`. Matching individual words is *not* a signal - speech is too dense for that to beat chance.
- Vary shot size: aerial establishing → mid → close-up on faces/numbers; add `shake` only on impacts.
- **Camera motion - choose one style per series and keep it.** Two styles occur, and no reference falls between them: *steady* (19-41 % of shots have camera or subject motion; the characters' animation carries the energy) in 6 videos, including all 5 Shape-A videos; and *moving* (71-95 % of shots have a push-in, orbit, dolly or track) in 5 videos, all Shape B/C. Default: Shape A -> steady, Shape B -> moving. Add `shake` only on impacts. (24 fps sources were resampled to 30 fps, which slightly understates motion in the 24 fps ones.)
- **Shot length.** About one shot per second: median shot 0.93 s (0.63-1.50 s), 7-13 cuts per 10 s, **flat from start to end** (no ramp-up, no slow-down). For a 50 s video that is ~35-65 shots; `check_pacing.py` prints the range for the actual voiceover length. The first shot is <= 1.3 s (see the opening contract).

Install it with the Studio `multi_edit` tool (create `StarterPlayer.StarterPlayerScripts.Cinematic` as a LocalScript, first edit with empty `old_string`); put the captions module from step 2 in `ReplicatedStorage.CineCaps`. Later fixes are small `multi_edit` replacements - keep your local copy in sync.

Workspace attributes drive it: `CineStartAt` (seconds), `Countdown` (seconds of black slate), `ShowCaptions`, `CineSpeed`.

### 6. Preview and polish loop

1. `start_stop_play` → `video_capture` start → wait with a **Server** `execute_luau` (`task.wait(29)`) → stop capture → stop play. Never run Client `execute_luau` during a take (it resets the camera).
2. The capture is capped at 30 s, so preview in halves: `CineStartAt=0` then `CineStartAt=<mid>` with `Countdown=4`.
3. `bash scripts/make_preview.sh preview.mp4 vo.mp3 music.mp3 "takeA.mp4:0" "takeB.mp4:25.4" -- "crack.mp3@25.8@0.9"` finds the end of each black slate, crops 9:16, joins the halves, mixes VO + music + SFX cues, and writes `preview_sheet.png`. (Copy takes out of the Roblox capture folder first. On Windows Git Bash, pass Windows-style paths to Python.) Read the sheet like a director: subject centred? faces visible? device readable? anything clipping through props? Fix, re-record only the affected half.
4. Two or three passes is normal. Send the user the preview mp4 (it is choppy - say so).

### 7. Hand-off for the real take

Set `CineStartAt=0`, `Countdown=5`, save the place (`save_place`). **Captions:** every reference has burned-in captions from frame 0 (11 of 11), so keep `ShowCaptions = true`. Only turn it off if the creator says they caption in their editor - then remind them that nothing else in this pipeline produces captions. Tell the user exactly:

1. Press Play in Studio, start OBS during the countdown (record the Studio window or full screen at 60 fps).
2. In the editor, cut at the frame where black turns into the first shot - that is t = 0 of `vo.mp3`.
3. Crop to the centre 9:16, drop in `vo.mp3`, the music and SFX at the cue times you list.

Deliver: `script.md`, `vo.mp3`, `vo_timing.json`, any music/SFX files, `assets.json`, the cinematic source, the preview, and a short list of known rough spots.

## Files in this skill

- `references/gotchas.md` - Studio/MCP/Forge pitfalls and their fixes, default animation ids, coordinate conventions. **Read first.**
- `references/shot-recipes.md` - camera and event recipes for common story beats (hook aerial and whip-in, number close-up, mockery over-the-shoulder, stunt, fall, sacrifice, reveal, ending pull-back, loop ending, running-gag callback, dread build).
- `references/evidence.md` - the measurements behind every rule: per-video timestamps, ranges, confidence and what each rule was chosen over. **Read before changing a number.**
- `references/creator-profile.md` - who this is for, their tools and limits. Personal; never changes what the evidence says.
- `assets/CastKit.lua` - character factory (classic head, image or drawn faces, clothing templates or catalog ids, life-number tag, ground placement).
- `assets/DrawFace.lua` - free code-drawn classic faces (smile, laugh, sad, scared, determined, shocked).
- `assets/Cinematic.template.lua` - the timeline engine with two example shots.
- `scripts/voiceover.py` - free local TTS (Kokoro) + Whisper word timings → `vo.mp3`, `vo_timing.json`, `CineCaps.lua`. Uses `scripts/vo_common.py`.
- `scripts/crop_faces.sh` - cut a Forge 3x2 face sheet into six 512px transparent face decals.
- `scripts/make_preview.sh` - turn MCP takes into a synced 9:16 preview with audio and a contact sheet.
- `scripts/check_pacing.py` - compare `vo_timing.json` with the measured reference ranges (words per minute, gaps, dead air, suggested shot count).
- `scripts/analyze_video.py` - frame-by-frame (30 fps) analysis of any vertical video: cuts, shot lengths, camera motion, loudness, Whisper word times, contact sheets. Run it on your own clips, or on controls, to extend the evidence.
