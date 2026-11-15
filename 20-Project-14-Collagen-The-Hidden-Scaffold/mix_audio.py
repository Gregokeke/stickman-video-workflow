from pathlib import Path
import json,subprocess
import numpy as np,soundfile as sf
P=Path(__file__).parent;R=48000;duration=json.loads((P/'storyboard.json').read_text())['duration'];n=round(duration*R)
cues=json.loads((P/'sound-cues.json').read_text());fx=np.zeros((n,2),np.float64)
for c in cues:
 a,sr=sf.read(P/c['file'],always_2d=True);assert sr==R
 if a.shape[1]==1:a=np.repeat(a,2,axis=1)
 a=a[:,:2]*10**(c['gain_db']/20);start=round(c['start']*R);assert start+len(a)<=n,(c['source_id'],'tail would truncate')
 fx[start:start+len(a)]+=a
voice,sr=sf.read(P/'assets/audio/narration.wav',always_2d=True);assert sr==R and len(voice)<=n
v=np.zeros_like(fx);v[:len(voice)]=np.repeat(voice,2,axis=1)
sf.write(P/'assets/audio/effects.wav',fx,R,subtype='PCM_24');sf.write(P/'assets/audio/premaster.wav',v+fx,R,subtype='FLOAT')
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(P/'assets/audio/premaster.wav'),'-af','loudnorm=I=-16:TP=-1.8:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True);m=json.JSONDecoder().raw_decode(r.stderr[r.stderr.rfind('{'):])[0]
f=f'loudnorm=I=-16:TP=-1.8:LRA=11:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:measured_LRA={m["input_lra"]}:measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true:print_format=json'
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-y','-i',str(P/'assets/audio/premaster.wav'),'-af',f,'-ar','48000','-c:a','pcm_s24le',str(P/'assets/audio/mix.wav')],capture_output=True,text=True,check=True)
o=json.JSONDecoder().raw_decode(r.stderr[r.stderr.rfind('{'):])[0];(P/'audio-mix-metadata.json').write_text(json.dumps(dict(input=m,output=o,duration=duration,cue_count=len(cues),normal_speed_auditory_review=False),indent=2));(P/'assets/audio/premaster.wav').unlink();print(o)
