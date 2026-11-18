# Chosen Company

The finished video is in `renders/Chosen-Company.mp4`. The editable composition includes 39 ready-to-use PNG layers, the original and tightened narration, effects clips and stem, the final mix, local fonts and the bundled GSAP runtime.

Open `index.html` in the HyperFrames preview. Edit scene timing and placement in `storyboard.csv`, motion and presenter cues in `animation.js`, and word alignment in `words.json`. Run `python3 make_captions.py` after editing word alignment, then run `python3 build.py` to update the editable composition.

To export a new render, use Node.js 22 or later, Chromium and FFmpeg. Run `npm ci`, then `npm run render`. Set `CHROME_PATH` if Chromium is installed at a custom path. Set `CHOSEN_OUTPUT_DIR` to export to another folder. To rebuild the audio mix, install the Python dependencies from `requirements.txt` and run `python3 mix.py`. Cue timings and effect credits are bundled with the source.
