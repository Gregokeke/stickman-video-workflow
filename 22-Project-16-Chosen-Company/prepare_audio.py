"""Provisional acoustic silence edit. Listening is explicitly still required."""
from pathlib import Path
import json,re,hashlib
import numpy as np
import soundfile as sf
P=Path(__file__).parent
if not (P/'assets/audio/original-decoded.wav').exists():
 import subprocess
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(P/'assets/audio/original.mp3'),'-ac','1','-ar','48000','-c:a','pcm_f32le',str(P/'assets/audio/original-decoded.wav')],check=True)
x,sr=sf.read(P/'assets/audio/original-decoded.wav',dtype='float32')
(P/'production').mkdir(exist_ok=True)
log_path=P/'production/silence-fine-48.log'
if not log_path.exists():
 import subprocess
 r=subprocess.run(['ffmpeg','-hide_banner','-i',str(P/'assets/audio/original.mp3'),'-af','silencedetect=noise=-48dB:d=0.02','-f','null','-'],capture_output=True,text=True,check=True)
 log_path.write_text(r.stderr)
log=log_path.read_text()
starts=[float(s) for s in re.findall(r'silence_start: ([\d.]+)',log)]
ends=[float(s) for s in re.findall(r'silence_end: ([\d.]+)',log)]
assert len(starts)==len(ends)
cuts=[]
def near_zero(v):
 i=round(v*sr);l=max(0,i-48);r=min(len(x),i+48)
 return l+int(np.argmin(np.abs(x[l:r])))
for a,b in zip(starts,ends):
 # Boundary handles lie INSIDE acoustically near-silent intervals.
 l=near_zero(a+(.003 if a==0 else .008))
 r=near_zero(b-(.003 if b>=len(x)/sr-.002 else .008))
 if r-l>=sr*.002:
  peak=float(np.max(np.abs(x[l:r])))
  assert peak<=10**(-47.9/20)
  cuts.append(dict(start_sample=l,end_sample=r,start=l/sr,end=r/sr,peak_dbfs=20*np.log10(max(peak,1e-12)),method='full-recording -48dB sample-amplitude silence, >=20ms candidate; individually retained low-amplitude handles; near-zero join boundaries',listened=False))
keeps=[];cursor=0;out=0
for c in cuts:
 if c['start_sample']>cursor:
  n=c['start_sample']-cursor;keeps.append(dict(source_start_sample=cursor,source_end_sample=c['start_sample'],output_start_sample=out,output_end_sample=out+n));out+=n
 cursor=c['end_sample']
if cursor<len(x):keeps.append(dict(source_start_sample=cursor,source_end_sample=len(x),output_start_sample=out,output_end_sample=out+len(x)-cursor))
y=np.concatenate([x[k['source_start_sample']:k['source_end_sample']] for k in keeps])
sf.write(P/'assets/audio/narration.wav',y,sr,subtype='FLOAT')
review=[];review_map=[]
for i,c in enumerate(cuts):
 t=sum(k['output_end_sample']-k['output_start_sample'] for k in keeps if k['source_end_sample']<=c['start_sample'])
 a=max(0,t-round(.38*sr));b=min(len(y),t+round(.48*sr))
 review_map.append(dict(cut=i+1,source_start=c['start'],source_end=c['end'],output_join=t/sr,audition_start=sum(len(z) for z in review)/sr))
 review += [y[a:b],np.zeros(round(.22*sr),dtype=np.float32)]
report=dict(status='whole-recording acoustic edit; listening unverified',sample_rate=sr,original_duration=len(x)/sr,tightened_candidate_duration=len(y)/sr,removed_duration=(len(x)-len(y))/sr,cuts=cuts,keeps=keeps,join_audition_map=review_map,retained_samples_exact=True,playback_speed_changed=False,full_recording_listened=False,every_join_listened=False,remaining_gap_audit='Detected near-silent intervals shortened with articulation handles. Quiet/expression classification cannot be certified without listening.',original_sha256=hashlib.sha256((P/'assets/audio/original.mp3').read_bytes()).hexdigest())
(P/'audio-edits.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:report[k] for k in ['status','original_duration','tightened_candidate_duration','removed_duration']}))
