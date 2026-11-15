from pathlib import Path
from scipy.io import wavfile
import numpy as np,json,subprocess,shutil
P=Path(__file__).parent;SR=48000;D=53.;pack=P/'assets/sfx';pack.mkdir(exist_ok=True)
manifest_path=P/'assets/references/sfx-manifest.json'
if not manifest_path.exists():shutil.copy2(P.parents[1]/'production/sound-effects/Manifest.json',manifest_path)
M=json.loads(manifest_path.read_text());clips={x['id']:x for x in M['clips']}
# Audible attack, pack ID, desired effect peak dBFS, visible motivation.
Q=[(.10,'O01',-11,'opening tired host'),(1.70,'B20',-10,'focus arrival'),(3.02,'B31',-11,'exhausted bed arrival'),(4.67,'B27',-15,'alarm bell articulation'),(5.61,'O01',-10,'body cutaway'),(7.09,'B08',-12,'cell extraction'),(8.19,'A11',-12,'mitochondrion extraction'),(9.17,'B06',-13,'lazy sofa travel'),(10.66,'C18',-14,'not-lazy reversal'),(11.67,'B20',-11,'stress desk arrival'),(13.81,'B31',-10,'vessel arrival'),(15.62,'C20',-14,'cracked defense'),(17.14,'B06',-13,'weak energy capsule'),(17.65,'B02',-15,'energy slots drain'),(19.43,'O01',-10,'solution host'),(20.27,'B15',-12,'ingredient tray emergence'),(21.19,'B20',-10,'ginger extraction'),(21.99,'B31',-11,'circulation cutaway'),(23.34,'B08',-12,'active mitochondrion extraction'),(24.92,'O01',-10,'lemon arrival'),(25.98,'B15',-12,'vitamin C extraction'),(26.65,'C14',-16,'shield resolves'),(28.47,'B20',-10,'acerola arrival'),(30.70,'B06',-14,'tissue reveal'),(31.30,'B19b',-17,'tissue gap closes'),(32.06,'O01',-10,'apple arrival'),(32.91,'B08',-12,'fiber extraction'),(33.58,'B31',-12,'glucose arrival'),(34.56,'B20',-11,'energy battery arrival'),(35.43,'C14',-16,'stable energy state'),(36.48,'O01',-10,'agave fan reveal'),(37.20,'A11',-12,'prebiotic extraction'),(38.02,'B31',-11,'gut cross section'),(38.73,'B08',-16,'prebiotic delivery reaches lumen'),(39.92,'B20',-10,'cayenne arrival'),(41.20,'B15',-12,'oxygen delivery'),(42.54,'B06',-14,'circulation return'),(43.49,'O01',-10,'healthy hero'),(44.63,'B31',-11,'shield hero'),(46.12,'B20',-11,'energy summary'),(48.17,'O01',-11,'daily calendar and tray'),(48.49,'B27',-16,'calendar check cascade'),(49.85,'B31',-11,'juicer arrival'),(50.29,'C01',-20,'motor dial and blade mechanism'),(51.31,'B19b',-17,'final drink resolution')]
# Existing editable cue data overrides the initial cue seed. Revisions do not touch narration.
if (P/'sound-cues.json').exists():
 Q=[(c['action_time'],c['id'],c['peak_dbfs'],c['action']) for c in json.loads((P/'sound-cues.json').read_text())]
(P/'production').mkdir(exist_ok=True)
fx=np.zeros((round(D*SR),2),np.float64);records=[]
for attack,id,peak,action in Q:
 c=clips[id];name=Path(c['wav']).name;dst=pack/name
 if not dst.exists():shutil.copy2(P.parents[1]/'production/sound-effects'/c['wav'],dst)
 sr,z=wavfile.read(dst);assert sr==SR
 z=z.astype(float)/(2147483648 if z.dtype.itemsize==4 else 32768)
 if z.ndim==1:z=np.repeat(z[:,None],2,axis=1)
 onset=max(0,attack-c.get('attack_offset_ms',0)/1000);i=round(onset*SR);gain=10**(peak/20)/max(np.max(np.abs(z)),1e-9);z*=gain
 assert i+len(z)<=len(fx),(id,onset,len(z)/SR)
 fx[i:i+len(z)]+=z
 records.append({'id':id,'file':'assets/sfx/'+name,'action_time':attack,'start':onset,'peak_dbfs':peak,'gain':gain,'attack_offset_ms':c.get('attack_offset_ms',0),'action':action,'full_tail':True})
sr,voice=wavfile.read(P/'audio/narration.wav');assert sr==SR
voice=voice.astype(float)/2147483648;v=np.zeros(len(fx));v[:len(voice)]=voice
for attack,id,peak,action in Q:
 if peak>-13:
  lo=max(0,round((attack-.02)*SR));hi=min(len(v),round((attack+.25)*SR));t=np.linspace(0,np.pi,hi-lo);v[lo:hi]*=1-(1-10**(-.7/20))*np.sin(t)**2
# Input retains floating point summing headroom; mastering is measured below.
mix=v[:,None]+fx;wavfile.write(P/'audio/effects.wav',SR,fx.astype(np.float32));wavfile.write(P/'audio/premaster.wav',SR,mix.astype(np.float32))
probe=subprocess.run(['ffmpeg','-hide_banner','-i',str(P/'audio/premaster.wav'),'-af','loudnorm=I=-16:TP=-1.8:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
s=probe.stderr[probe.stderr.rfind('{'):];m=json.JSONDecoder().raw_decode(s)[0]
f='loudnorm=I=-16:TP=-1.8:LRA=11:measured_I='+m['input_i']+':measured_TP='+m['input_tp']+':measured_LRA='+m['input_lra']+':measured_thresh='+m['input_thresh']+':offset='+m['target_offset']+':linear=true:print_format=json'
r=subprocess.run(['ffmpeg','-v','info','-y','-i',str(P/'audio/premaster.wav'),'-af',f,'-ar','48000','-c:a','pcm_s24le',str(P/'audio/mix.wav')],capture_output=True,text=True,check=True)
(P/'sound-cues.json').write_text(json.dumps(records,indent=2));(P/'production/audio-mastering.json').write_text(json.dumps({'first_pass':m,'second_pass_log':r.stderr,'listening':'Unverified; no audible perception interface. Objective loudness and full-tail checks performed.'},indent=2));(P/'audio/premaster.wav').unlink();print('mixed',len(Q),'cues',len(set(q[1] for q in Q)),'sources')
