"""Build exact phrase captions from the saved local narration alignment."""
from pathlib import Path
import json,re
p=Path(__file__).resolve().parent
words=json.loads((p/'words.json').read_text())
raw=' '.join(w['word'] for w in words)
edges=[0,5,7,11,15,18,24,27,29,32,35,39,42,46,50,54,55,59,61,64,68,70,73,79,85,89,93,96,100,105,109,len(words)]
captions=[]
for index,(a,b) in enumerate(zip(edges,edges[1:])):
 phrase=' '.join(w['word'] for w in words[a:b]).replace('home bodies','homebodies').replace('self -respect','self-respect')
 captions.append(dict(id=f'cap{index}',start=words[a]['start'],end=words[b]['start'] if b<len(words) else 1144/30,text=phrase))
norm=lambda value:re.sub(r'[^a-z0-9]','',value.lower())
assert norm(' '.join(c['text'] for c in captions))==norm(raw)
(p/'captions.json').write_text(json.dumps(captions,indent=2))
