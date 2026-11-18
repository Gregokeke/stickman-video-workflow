import csv
import json
from pathlib import Path
import subprocess

import numpy as np
import soundfile as sf

project = Path(__file__).resolve().parent
audio = project / "assets/audio"
pack = project.parent.parent / "sound-effects/Sound-Effects-Pack"
cue_file = project / "sound-cues.json"
if cue_file.exists():
    library = {cue["id"]: cue["provenance"] for cue in json.loads(cue_file.read_text())}
else:
    with (pack / "Index.csv").open(encoding="utf-8-sig") as index:
        library = {row["id"]: row for row in csv.DictReader(index)}
rate = 48000
duration = 1144 / 30
effects = np.zeros((round(duration * rate), 2), np.float32)
voice, sample_rate = sf.read(audio / "narration.wav", dtype="float32")
assert sample_rate == rate
narration = np.zeros_like(effects)
narration[:len(voice)] = voice[:, None]

cue_plan = [('B06', 0.82, -24, 'Peers pass'), ('B15', 2.18, -22, 'Loner settles onto bench'), ('C10', 2.92, -22, 'Homebody arrives'), ('B20', 4.79, -20, 'Umbrella sweeps upward'), ('B16', 6.37, -19, 'Joined hands and lift'), ('C08', 7.27, -23, 'Shared laugh emphasis'), ('B31', 8.23, -22, 'Social host arrives'), ('B18', 9.22, -20, 'Circle joins'), ('C14', 10.51, -23, 'Feedback arrives'), ('B21', 11.66, -24, 'Crowd clears into solitude'), ('B06', 12.92, -25, 'Thought loop emerges'), ('B27', 13.68, -20, 'Clock starts'), ('B20', 14.17, -23, 'Adrenal close-up'), ('B15', 15.16, -21, 'Cortisol detail settles'), ('B06', 16.51, -24, 'Neural network reveals'), ('B31', 17.68, -22, 'Brain moves into frame'), ('B20', 18.54, -22, 'Synapse extraction'), ('B16', 19.42, -19, 'Vesicle releases'), ('B35', 19.68, -20, 'Receptor contact'), ('B06', 20.47, -24, 'Quiet window transition'), ('B02', 22.25, -23, 'Pencil makes contact'), ('B18', 23.3, -24, 'Polite conversation begins'), ('B21', 24.72, -23, 'Energy fades'), ('B06', 26.51, -24, 'Quiet space returns'), ('B15', 29.03, -22, 'Steady boundary pose'), ('B16', 30.39, -22, 'Invitation extends'), ('B20', 32.16, -23, 'Trousers pulled on'), ('B27', 34.23, -22, 'Threshold step'), ('B08', 35.04, -21, 'Friend welcomes'), ('B17', 36.39, -22, 'Shared closing laugh')]
records = []
for sound, at, gain, reason in cue_plan:
    entry = library[sound]
    local = project / "assets/sfx" / Path(entry["wav"]).name
    if not local.exists():
        local.hardlink_to(pack / entry["wav"])
    samples, actual_rate = sf.read(local, dtype="float32", always_2d=True)
    assert actual_rate == rate and samples.shape[1] == 2
    start = max(0, round((at - float(entry["attack_offset_ms"]) / 1000) * rate))
    end = start + len(samples)
    assert end <= len(effects)
    effects[start:end] += samples * (10 ** (gain / 20))
    records.append({"id": sound, "action": reason, "attack_seconds": at, "start_sample": start, "end_sample": end, "level_db": gain, "file": str(local.relative_to(project)), "provenance": entry})
sf.write(audio / "effects.flac", effects, rate, subtype="PCM_24")
from io import BytesIO
premaster=BytesIO()
sf.write(premaster,narration+effects,rate,subtype="FLOAT",format="WAV")
subprocess.run(["ffmpeg","-y","-v","error","-i","pipe:0","-af","loudnorm=I=-16:TP=-1.8:LRA=7","-ar",str(rate),"-c:a","pcm_s24le",str(audio / "mix.wav")],input=premaster.getvalue(),check=True)
(project / "sound-cues.json").write_text(json.dumps(records, indent=2))
