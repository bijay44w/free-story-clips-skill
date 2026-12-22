# free-story-clips

![Heart Forest example made with free-story-clips](preview.jpg)

Make vertical animated story videos from any script. **100% free stack.**

- Kokoro local English TTS, default voice `af_heart` speed 1.0 (no API key, no paid voice)
- Music ducked -18dB under voice, voice EQ/compression, about -15 LUFS
- Word-synced captions
- Three.js + Remotion, 1080x1920 30fps
- CC0-only 3D models/textures: Kenney, ambientCG, Poly Haven, Quaternius
- Toon trees + real CC0 toon grass included
- Chunk rendering for weak CPUs + flicker/black/freeze QA

## Quality rule
Real CC0 models per named place/object (gym = gym equipment, street = car + buildings + lamps, room = bed/desk/sofa/lamp), never the same placeholder props reused across scenes. Bright indoor scenes, no in-scene text/signs (captions only), detailed environment, and a preview still checked for every scene before rendering. Different background and ground/floor in every scene, no shared green ground/sky. Full rule in `SKILL.md`.

## Quick start
```bash
pip install kokoro soundfile
python scripts/script_to_scenes.py examples/heart-forest.txt -o plan.json
python scripts/kokoro_voice.py plan.json
python scripts/cc0_fetch.py --list
node scripts/render_chunks.mjs --help
python scripts/qa_video.py out/final.mp4
```

## Free CC0 sources
| Source | Use | License |
|---|---|---|
| kenney.nl/assets | nature, props, characters | CC0 |
| ambientcg.com | textures, HDRIs | CC0 |
| polyhaven.com | HDRIs, textures, models | CC0 |
| quaternius.com | animated models | CC0 |

Always log assets in `assets/LICENSES.md`. See `references/cc0-checklist.md`.

Based on the MIT-licensed ricks-clip skill by JosuaZxz. See NOTICE.

## Fresh script + background diversity gate
Every video gets a fresh script (only a user-named hook may repeat) and visibly different detailed places per scene. Preview contact sheet must pass background/floor/place diversity, including against the previous video, before rendering. Full rule in `SKILL.md`.

## Animation quality + voices
True 30fps character animation (no 15fps quantization), easing, squash & stretch, walk/run cycles, word-synced gestures/mouth shapes, smooth blink/head tilt, varied camera push/pan per scene, 3s animation test before full render. Voices: `af_heart` default, `am_michael` man voice option, never British unless asked.
