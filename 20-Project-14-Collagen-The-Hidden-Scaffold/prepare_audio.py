"""Restore the approved acoustic edit from exact retained decoded-PCM samples.
Normal visual revisions reuse narration.wav and words.json; no STT or new voice.
"""
from pathlib import Path
import json,numpy as np,soundfile as sf
P=Path(__file__).parent;m=json.loads((P/'audio-edits.json').read_text());x,sr=sf.read(P/'assets/audio/original.wav',dtype='int32');assert sr==m['sample_rate']
y=np.concatenate([x[a:b]for a,b in m['kept_samples']]);sf.write(P/'assets/audio/narration.wav',y,sr,subtype='PCM_32');print('Restored',len(y),'unaltered retained samples')
