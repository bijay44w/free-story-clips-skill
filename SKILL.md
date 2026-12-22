---
name: free-story-clips
description: "Make 9:16 animated story Shorts/Reels from any script, 100% free: Kokoro local English TTS, word captions, Three.js + Remotion vertical render, CC0-only models (Kenney, ambientCG, Poly Haven, Quaternius), toon trees/grass, chunk rendering, flicker/black/freeze QA. No paid APIs, no Hindi voice by default. Use for any script-to-animated-story video."
---

# Free Story Clips

Any script -> vertical animated story video. Free stack only.

## Rules
- Voice: Kokoro TTS local, English default (`bm_george` / `af_heart`). No paid TTS. No Hindi unless user explicitly asks.
- Models/textures: CC0 only. Sources: Kenney, ambientCG, Poly Haven, Quaternius. Every asset needs `assets/LICENSES.md` entry: name, author, source URL, license, date. Reject unknown-license assets.
- Render: Three.js scene in Remotion, 1080x1920, 30fps, captions word-synced.
- Style: toon-shaded trees/grass (real CC0 grass models, never flat spikes/blobs), outlines, soft shadows, readable simple scenes.
- Preview stills first, get approval, then full render.

## Workflow
1. Script -> scenes: `python scripts/script_to_scenes.py examples/heart-forest.txt -o plan.json`
2. Voice + word timing: `python scripts/kokoro_voice.py plan.json` -> `public/audio/voice.wav`, `words.json`
3. CC0 assets: `python scripts/cc0_fetch.py --list` / `--check assets/` (license checklist)
4. Build scene from `templates/` (Three.js toon world, instanced trees/grass).
5. Preview: render 6-10 stills, contact sheet, show user.
6. Chunk render: `node scripts/render_chunks.mjs --workers 2 --scale 0.5` then concat + upscale. CPU: 2 workers max, instance everything, no grass shadows, cap shadow map 1024, far-grass density low.
7. QA: `python scripts/qa_video.py out/final.mp4` (blackdetect, freezedetect, flicker frame-diff, audio levels). Fix before delivery.
8. Deliver MP4 + contact sheet. Never publish without user approval.
