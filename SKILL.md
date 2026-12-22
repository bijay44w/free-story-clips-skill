---
name: free-story-clips
description: "Make 9:16 animated story Shorts/Reels from any script, 100% free: Kokoro local English TTS, word captions, Three.js + Remotion vertical render, CC0-only models (Kenney, ambientCG, Poly Haven, Quaternius), toon trees/grass, chunk rendering, flicker/black/freeze QA. No paid APIs, no Hindi voice by default. Use for any script-to-animated-story video."
---

# Free Story Clips

Any script -> vertical animated story video. Free stack only.

## Rules
- Voice: Kokoro TTS local, English default **`af_heart`, speed 1.0, lang `en-us`** (user-picked Dec 22, 2026; `bm_george` at speed 1.08 sounded formal/fast/bad, do not use as default). No paid TTS. No Hindi unless user explicitly asks.
- Audio mix: voice first, music ducked **-18dB under voice** while speaking (sidechain/envelope ducking, lift ~+8dB in gaps/tail only). Voice EQ (highpass 80Hz, +3dB presence ~3kHz) + compression (3:1) + limiter, final loudness about -15 LUFS, true peak <= -1dB. Music over voice / no ducking is a fail.
- Models/textures: CC0 only. Sources: Kenney, ambientCG, Poly Haven, Quaternius. Every asset needs `assets/LICENSES.md` entry: name, author, source URL, license, date. Reject unknown-license assets.
- Render: Three.js scene in Remotion, 1080x1920, 30fps, captions word-synced.
- Style: toon-shaded trees/grass (real CC0 grass models, never flat spikes/blobs), outlines, soft shadows, readable simple scenes.
- Preview stills first, get approval, then full render.

## Quality rule: real models per scene (no reused placeholders)
Fast production is not an excuse for low quality. For every scene, list the named place/objects in the script line first, then search/download OPEN CC0 models for exactly those things before building:
- Gym named -> real gym equipment (dumbbells, bench, treadmill, rack). Car/street named -> real car model + buildings, road, street lamps. Room/bedroom named -> real bed, desk, sofa, lamp, rug. Park named -> bench, lamp, trees.
- Search CC0 sources in order: Kenney kits (car, furniture, city commercial/suburban/roads, nature), Quaternius, Poly Haven. Check the licence on the model page: CC0 only, reject CC-BY/unknown even if the model is perfect. Log every model in `assets/LICENSES.md` (name, author, source URL, license, date).
- Never reuse the same placeholder props across scenes. Each scene gets its own place-specific models; a generic bench/box/phone repeated everywhere is a fail. If no CC0 model exists for an object (e.g. treadmill, brain, smartphone), say so honestly, build that one object in detail from parts, and surround it with real CC0 models so the scene still reads as the named place.
- Indoor scenes must be bright: light walls/floor, strong hemisphere + key light, window/poster detail. Dark brown/grey rooms are a fail.
- No in-scene text/signs/labels at all (no THE LOOP / GYM+STUDY / TOUCH GRASS boards). Captions carry the words; the environment carries the meaning. Detailed environment every scene: street lamps/windows/road markings/crosswalk, room rug/poster/lamp/shelf/curtains, lab screens/flasks/pipes, gym mirrors/racks/weights/mats, park flowers/path/lamps/fence, sunset clouds/birds/fence. Empty walls/floors are a fail.
- Different background AND ground/floor in EVERY scene. No shared green ground, no shared sky across scenes. Street = asphalt + buildings + car; living room = wood floor + walls; brain = dark lab; replay = purple void; bedroom = night room; phone loop = desk closeup; gym = rubber floor + equipment + mirrors; empty = gray concrete room; park = grass + bench + trees (the only grass scene); sunset = asphalt road. If two preview stills could be the same place, rebuild one.
- Preview check every scene: render one still per scene, make a contact sheet, and look at each frame for (1) named place readable, (2) real models not placeholders, (3) bright indoor, (4) no in-scene text, detailed environment, (5) character/captions not blocked. Fix and re-check before the full render.

## Workflow
1. Script -> scenes: `python scripts/script_to_scenes.py examples/heart-forest.txt -o plan.json`
2. Voice + word timing: `python scripts/kokoro_voice.py plan.json` (default `af_heart`, speed 1.0) -> `public/audio/voice.wav`, `words.json`. Retime shots/captions to the actual voice timing, never stretch voice to old timing. Mix music ducked -18dB under voice (see Rules).
3. CC0 assets per named place/object (see Quality rule): `python scripts/cc0_fetch.py --list` / `--check assets/` (license checklist)
4. Build scene from `templates/` (Three.js toon world, instanced trees/grass).
5. Preview: render one still per scene, contact sheet, check every scene (place readable, real models, bright indoor, no in-scene text, detailed environment), show user.
6. Chunk render: `node scripts/render_chunks.mjs --workers 2 --scale 0.5` then concat + upscale. CPU: 2 workers max, instance everything, no grass shadows, cap shadow map 1024, far-grass density low.
7. QA: `python scripts/qa_video.py out/final.mp4` (blackdetect, freezedetect, flicker frame-diff, audio levels). Fix before delivery.
8. Deliver MP4 + contact sheet. Never publish without user approval.

## Hard check: fresh script + background diversity (Dec 22, 2026)
- Fresh script per video: never reuse lines from a previous video except a user-named hook/title phrase (e.g. "STOP GOONING"). New angle, new jokes/metaphors, new ending. If a line could be pasted from the last video, rewrite it.
- Background diversity gate BEFORE full render: render one still per scene, build a contact sheet, and pass/fail it out loud. Every scene must differ in place, background color/sky/wall, AND ground/floor material/color from every other scene, and from the previous video's scenes. No two stills may look like the same place, same ground, or same sky. Reusing the last video's environment set with a new character/script is a fail.
- Name each scene's place before building (e.g. beach boardwalk, kitchen, classroom, neon night street, basement, office, rooftop, snow mountain, river forest, pier sunset) and build detailed place-specific props/models for it. If the contact sheet fails diversity, rebuild scenes and re-preview. Never start the full render on a failed sheet.

## Animation quality rule (Dec 23, 2026)
Stiff/static character = fail, even if backgrounds are good.
- True 30fps character animation: never quantize character redraw to every 2nd frame (15fps). Redraw pose every frame.
- Easing everywhere: entrance pop with ease-out-back overshoot + anticipation crouch, gestures decay with exponential easing, camera moves smootherstep. No linear/robotic motion.
- Squash & stretch around feet pivot: crouch before jump/gesture, stretch on word pulse, landing squash on run/walk/exercise steps. Volume-preserving (sx inverse of sy).
- Walk/run cycle: legs swing with knee lift, arms swing opposite to legs, body bob at 2x step frequency, forward lean on run. No sliding feet pose held.
- Word-synced gestures: hands jab outward on each spoken word start (exp decay), head tilt + bob pulse on words. Mouth shapes from current word vowels: round for o/u, wide for e/i, open by vowel count; never generic sine mouth.
- Blink with eyelid scale (smooth close/open), head tilt idle sway, breathing bob. No frozen face between lines.
- Camera per scene, never same move twice: push-in hook, pan, descend, tracking run, final push to camera; micro handheld sway for parallax. Character big in frame (catchy), captions not covering face.
- Gate: render 3s animation test clip + contact sheet and check motion (frame strip) BEFORE full render. If stiff, fix animation, do not render full.

## Voice options
- Default `af_heart` (female) speed 1.0 en-us. Man voice option: `am_michael` speed 1.0 en-us when user asks man voice. Never British `bm_george` unless asked. Music ducked -18dB under voice always.
