from pathlib import Path
import zipfile,json,hashlib
P=Path(__file__).parent;out=P.parents[1]/'Collagen-The-Hidden-Scaffold-Editable-Project.zip'
A=json.loads((P/'asset-plan.json').read_text())
for a in A:
 f=P/a['file']
 if f.exists():a['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
(P/'asset-sources.json').write_text(json.dumps(A,indent=2))
skip={'node_modules','.hyperframes','review','production','__pycache__'}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6)as z:
 for f in sorted(P.rglob('*')):
  r=f.relative_to(P)
  if not f.is_file()or any(x in skip for x in r.parts)or f.suffix in{'.tmp','.pyc'}or f.name in{'audio-mix-metadata.json','plan_sound.py'}:continue
  if 'renders'in r.parts and f.name not in{'Initial-Render.mp4','Collagen-The-Hidden-Scaffold.mp4'}:continue
  z.write(f,Path(P.name)/r)
with zipfile.ZipFile(out)as z:assert z.testzip()is None
print(json.dumps({'path':str(out.resolve()),'bytes':out.stat().st_size}))
