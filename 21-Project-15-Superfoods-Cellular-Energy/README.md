# Superfoods — Cellular Energy

Editable final composition for the supplied narration. Vertical 1080×1920, 30 fps, 53 seconds. The working narration is 52.154146 seconds, shortened from 60.604083 seconds without changing playback speed. It uses 37 original generated illustrations plus the reused diagonal instructor, 41 artwork placements and 45 supplied-pack sound cues.

## Open and render

Requires Node.js 22+ (tested on 24), Python 3.12+, FFmpeg on PATH and a Chromium-compatible Linux environment.

```bash
npm ci
python3 -m pip install -r requirements.txt
npm run build
npm run render -- renders/Superfoods-Cellular-Energy.mp4
```

The renderer captures the paused GSAP/HyperFrames-compatible composition deterministically at 30 fps, encodes H.264 and muxes the existing mixed stem to AAC. It uses the packaged Chromium unless CHROME_PATH is supplied. The bundled index.html also opens locally; the animation is intentionally paused at frame zero. In its browser console use `__timelines.main.seek(23.8, false)` to inspect a timestamp. For audio playback use the included audio/mix.wav or the rendered MP4. HyperFrames preview is available through `npm run preview`.

## Edit the production

- `storyboard.json`: authoritative placements, entrances, semantic source anchors, timed moves, instructor targets and phrase captions. `build.py` fits the actual PNG ink bounds and rebuilds index.html and storyboard-built.json. Update caption data here; captions.json is a timing reference export.
- `animation.js`: independent native mechanisms, exits, local interactions and target-tracking implementation. All visuals share the same snapped audio clock.
- `ANIMATION-VISION-BOARD.md`: final executed staging map. `DESIGN.md`: art direction. `asset-plan.json`: original concept prompts and planning intentions; the final staging map and code take precedence where execution differs.
- `assets/graphics`: every principal illustration as a separate transparent PNG. `rig-components.json`: native-coordinate masks. `asset-inventory.json`: provenance, ink bounds and original hashes. Cutout parts remain counted as their parent image.
- `words.json`, `captions.json`, `script.txt`: cached narration alignment and phrase map. Visual revisions reuse these; no new TTS or transcription is needed.
- `audio-edits.json`: exact retained/removed source intervals. `audio/original.mp3`: original supplied recording; `audio/narration.wav`: the working snapped narration. Preserve these when revising visuals.
- `sound-cues.json`: editable action times, pack IDs, effect peak targets and motivation. Run `python3 mix_audio.py` after cue changes; it rebuilds effects.wav and mix.wav from the local supplied sound clips and preserves their tails. Only the fourteen sound clips used in this final composition are bundled; add another supplied-pack WAV before selecting an unbundled pack ID. The `start` and `gain` fields are recalculated from action_time, pack attack offsets and peak_dbfs. Then render again.
- `audio/effects.wav`: independent effect stem. `audio/mix.wav`: mastered stereo mix. No music. Final audio uses AAC 256 kbps at 48 kHz.

## Review status and limits

A complete chronological visual review of the first encoded render produced one consolidated timestamped checklist; its eight corrections were applied as one batch before the corrected render. Review sheets, historical renders and review logs are deliberately excluded from this editable archive. Production records are delivered separately.

Audible verification remains incomplete: no available perception interface allowed listening to every snapped join, full narration or individual SFX. The user explicitly authorized production to continue with this limitation. Acoustic silence analysis, cached ASR, full-tail checks and objective loudness measurements do not replace that listening requirement. The 24 short retained quiet candidates remain preserved; no additional cuts were guessed. The video is rendered against this unchanged working narration.

Illustrations explain the supplied narration. They are schematic and do not establish clinical efficacy or imply measured biological values. Source structure references and sound-pack credits are included.
