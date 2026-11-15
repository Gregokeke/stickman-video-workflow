from pathlib import Path
from PIL import Image
import json,html,hashlib
P=Path(__file__).parent;S=json.loads((P/'storyboard.json').read_text());geom={}
def bounds(file):
 im=Image.open(P/file).convert('RGBA');b=im.getchannel('A').point(lambda a:255 if a>128 else 0).getbbox();assert b
 return im.width,im.height,b
def img(a,W,H):return f'<image href="{a["file"]}" width="{W}" height="{H}"/>'
def rigged_image(a,W,H,b):
 id=a['id'];base=img(a,W,H);bx,by,br,bb=b;bw=br-bx;bh=bb-by
 def split_bands(bands):
  out=''
  for name,y0,y1 in bands:
   clipx=220 if id=='vessel-sleeve'and name in ['upper','lower']else 0
   clipw=W-440 if clipx else W
   out+=f'<defs><clipPath id="clip-{id}-{name}"><rect x="{clipx}" y="{by+bh*y0-1.5}" width="{clipw}" height="{bh*(y1-y0)+3}"/></clipPath></defs><g id="part-{id}-{name}"><g clip-path="url(#clip-{id}-{name})">{base}</g></g>'
  return out
 if id=='crumbling-despair':
  polys=json.loads((P/'rigging.json').read_text())['polygons'];defs=f'<defs><mask id="crumb-body-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>'
  for poly in polys:defs+='<polygon points="'+' '.join(f'{x},{y}'for x,y in poly)+'" fill="black"/>'
  defs+='</mask>'
  for i,poly in enumerate(polys):defs+=f'<clipPath id="crumb-clip-{i}"><polygon points="'+' '.join(f'{x},{y}'for x,y in poly)+'"/></clipPath>'
  defs+='</defs>';out=defs+f'<g mask="url(#crumb-body-mask)">{base}</g>'
  for i in range(len(polys)):out+=f'<g id="crumb-fragment-{i}"><g clip-path="url(#crumb-clip-{i})">{base}</g></g>'
  return out
 if id in ['vessel-sleeve','reinforced-vessel']:
  return split_bands([('upper',0,.318),('core',.318,.506),('lower',.506,.78),('label',.78,1.02)]) if id=='vessel-sleeve' else split_bands([('upper',0,.36),('lower',.36,.75),('label',.75,1.02)])
 if id=='ruptured-vessel':return split_bands([('body',0,.76),('label',.76,1.02)]).replace('<g id="part-ruptured-vessel-label">','<g id="part-ruptured-vessel-label" transform="translate(0 220)">')
 if id=='peptides':return split_bands([('upper',0,.31),('middle',.31,.70),('lower',.70,1.02)])
 if id=='mouth-section':return split_bands([('crown',0,.65),('root',.65,.83),('label',.83,1.02)])
 if id=='spongy-gum':return split_bands([('surface',0,.29),('porous',.29,.78),('label',.78,1.02)])
 if id=='collagen-mesh':return split_bands([('upper',0,.33),('middle',.33,.66),('lower',.66,1.02)])
 if id=='fibroblast':
  edge=bx+bw*.80
  return f'<defs><clipPath id="fib-body"><rect width="{edge}" height="{H}"/></clipPath><clipPath id="fib-strand"><rect x="{edge}" width="{W-edge}" height="{by+bh*.7}"/></clipPath></defs><g clip-path="url(#fib-body)">{base}</g><g id="part-fibroblast-strand"><g clip-path="url(#fib-strand)">{base}</g></g>'
 if id=='facial-mesh':
  # Continuous displacement bends the center without slicing or separating joints.
  return f'<defs><linearGradient id="mesh-field"><stop offset="0" stop-color="rgb(128,128,128)"/><stop offset=".5" stop-color="rgb(128,255,128)"/><stop offset="1" stop-color="rgb(128,128,128)"/></linearGradient><filter id="mesh-bend" x="-30%" y="-50%" width="160%" height="220%" color-interpolation-filters="sRGB"><feImage href="assets/mesh-displacement.svg" x="{bx}" y="{by}" width="{bw}" height="{bh}" preserveAspectRatio="none" result="field"/><feFlood flood-color="rgb(128,128,128)" result="neutral"/><feComposite in="field" in2="neutral" operator="over" result="fieldfull"/><feDisplacementMap id="mesh-displacement" in="SourceGraphic" in2="fieldfull" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter><clipPath id="mesh-body"><rect width="{W}" height="{by+bh*.84}"/></clipPath><clipPath id="mesh-label"><rect y="{by+bh*.84}" width="{W}" height="{H}"/></clipPath></defs><g filter="url(#mesh-bend)"><g clip-path="url(#mesh-body)">{base}</g></g><g transform="translate(0 160)"><g clip-path="url(#mesh-label)">{base}</g></g>'
 return base

def native_extra(a,W,H,b):
 id=a['id'];bx,by,br,bb=b;bw=br-bx;bh=bb-by
 def pt(x,y):return bx+x*bw,by+y*bh
 def path(name,coords,stroke='#101010',width=.014):return f'<path id="{name}" d="{coords}" fill="none" stroke="{stroke}" stroke-width="{bw*width}" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>'
 def line(name,coords,stroke='#101010',width=.014):return path(name,coords,stroke,width)
 def circ(name,x,y,r,fill='white'):
  x,y=pt(x,y);return f'<circle id="{name}" cx="{x}" cy="{y}" r="{r*bw}" fill="{fill}" stroke="#101010" stroke-width="{bw*.004}" opacity="0"/>'
 out=''
 if id=='brushing-hook':
  out+=circ('basin-bead',.71,.49,.007,'#de0b13')
 if id=='afterlife':
  x,y=pt(.15,.15);xx,yy=pt(.85,.85);out+=line('afterlife-slash',f'M{x} {y} L{xx} {yy}',width=.045)
 if id=='surface-vessel':
  x,y=pt(.48,.13);xx,yy=pt(.52,.29);out+=path('surface-slit',f'M{x} {y} L{xx} {yy}',width=.01)
  for i in range(3):out+=circ('gum-bead'+str(i),.50,.23,.018,'#de0b13')
 if id=='capillary':
  out+=''.join(circ('lumen-cell'+str(i),.14,.28,.025,'#de0b13')for i in range(5))
 if id=='ruptured-vessel':
  # Individual dimensional red cells follow lumen then the illustrated floor breach.
  cell=next(x for x in S['actors']if x['id']=='red-cell');cw,ch,cb=bounds(cell['file']);cl,ct,cr,cbot=cb;cellw=cr-cl;cellh=(cbot-ct)*.79
  for i in range(5):
   x,y=pt(.20,.35);s=bw*.033/cellw
   out+=f'<g transform="translate({x} {y})"><g id="escape-cell{i}" opacity="0"><svg x="{-bw*.0165}" y="{-bw*.013}" width="{cellw*s}" height="{cellh*s}" viewBox="{cl} {ct} {cellw} {cellh}"><image href="{cell["file"]}" width="{cw}" height="{ch}"/></svg></g></g>'
 if id=='fine-lines':
  import numpy as np
  from scipy.ndimage import median_filter
  ar=np.array(Image.open(P/a['file']).convert('RGBA'))
  # Native crease centerline recovery from the ORIGINAL PNG, never from an overlay.
  sketches=[[(550,236),(650,216),(750,230),(850,216),(950,194),(1045,188)],[(404,319),(520,302),(650,320),(748,303),(900,270),(1081,290)],[(337,405),(470,389),(600,393),(708,369),(900,333),(1119,348)]]
  for n,anchors in enumerate(sketches):
   xs=np.linspace(anchors[0][0],anchors[-1][0],61).astype(int);ys=[]
   for x in xs:
    guess=np.interp(x,[p[0]for p in anchors],[p[1]for p in anchors]);lo=max(0,round(guess)-25);hi=min(H,round(guess)+26);rgb=ar[lo:hi,x,:3].astype(float);score=rgb[:,0]*.7+rgb[:,1]*.3;score[ar[lo:hi,x,3]<200]=999;ys.append(lo+int(score.argmin()))
   ys=median_filter(np.array(ys),size=3);d='M'+' L'.join(f'{x} {y}'for x,y in zip(xs,ys));out+=path('crease'+str(n),d,'#930b12',.005)
 if id=='repair-cell':
  # Exact upper-right membrane tips are (865,150) and (918,207).
  out+=path('repair-underlay','M864 150 Q884 167 918 207','#101010',.045)
  out+=path('repair-bridge','M864 150 Q884 167 918 207','#de0b13',.033)
  out+=''.join(circ('repair-vesicle'+str(i),.67,.66,.015,'#de0b13')for i in range(5))
 if id=='immune-cell':
  for i in range(5):out+=circ('immune-activation'+str(i),.31+(i%3)*.13,.22+(i//3)*.15,.018,'white')
 return out
parts=['<!doctype html><html><head><meta charset="utf-8"><title>Collagen — The Hidden Scaffold</title><style>@font-face{font-family:Caption;src:url(assets/fonts/caption-bold.ttf)}*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:white}#main{position:relative;width:1080px;height:1920px;background:#fff;overflow:hidden}#art{position:absolute;inset:0;width:1080px;height:1920px}.ink{filter:drop-shadow(-8px 12px 7px #0002)}.edge{position:absolute;inset:-20px;pointer-events:none;box-shadow:inset 95px 0 120px -40px #0009,inset -95px 0 120px -40px #0009,inset 0 65px 95px -40px #0006,inset 0 -65px 95px -40px #0006;z-index:40}.caption{position:absolute;top:232px;left:105px;width:790px;height:220px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:Caption,sans-serif;font-size:62px;font-style:italic;font-weight:700;letter-spacing:-1.2px;line-height:1.12;color:#101010;text-transform:uppercase;opacity:0;z-index:50}.accent{fill:#de0b13}.small{font:30px Caption,sans-serif;fill:#101010;text-anchor:middle}.label{font:40px Caption,sans-serif;fill:#101010;text-anchor:middle}</style></head><body>',f'<div id="main" data-composition-id="main" data-start="0" data-duration="{S["duration"]}" data-width="1080" data-height="1920"><svg id="art" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">']
for a in S['actors']:
 W,H,b=bounds(a['file']);bx,by,br,bb=b;scale=min(a['w']/(br-bx),a['h']/(bb-by));left=a['cx']-(bx+br)/2*scale;top=a['cy']-(by+bb)/2*scale
 geom[a['id']]=dict(native=[W,H],bbox=list(b),scale=scale,left=left,top=top,cx=a['cx'],cy=a['cy'],visible_width=(br-bx)*scale,visible_height=(bb-by)*scale)
 extra=native_extra(a,W,H,b)
 image=rigged_image(a,W,H,b)
 if a['id']=='fiber':image=f'<defs><filter id="fiber-soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="26"/></filter><mask id="fiber-mask" maskUnits="userSpaceOnUse" x="-100" y="-100" width="{W+200}" height="{H+200}"><rect id="fiber-window" x="-100" y="-100" width="{W+200}" height="{H+200}" fill="white" filter="url(#fiber-soft)"/></mask></defs><g mask="url(#fiber-mask)">{image}</g>'
 parts.append(f'<g id="{a["id"]}" opacity="0" data-actor="{a["id"]}"><g class="exit"><g class="travel"><g class="pose"><g class="acting"><g id="native-{a["id"]}" class="native ink" transform="translate({left} {top}) scale({scale})">{image}{extra}</g></g></g></g></g></g>')
for g in S['guides']:
 W,H,b=bounds('assets/graphics/'+g['pose']+'.png');g['native']=[W,H]
 mirror=f'translate({W} 0) scale(-1 1)'if g.get('flip')else ''
 parts.append(f'<g id="{g["id"]}" opacity="0" data-guide="true"><g class="guide-motion ink"><g class="guide-art" transform="{mirror}"><image href="assets/graphics/{g["pose"]}.png" width="{W}" height="{H}"/></g></g></g>')
parts.append('</svg><div class="edge" data-layout-ignore="true"></div>')
highlights={'blood','collagen,','collagen','spongy,','bleed.','capillaries','burst','bruise.','caves','sagging','lines.','c,','cherries.','bioflavonoids','repair','upgrade.'}
for c in S['captions']:
 words=c['text'].upper().split();markup=' '.join(f'<span style="color:#de0b13">{html.escape(w)}</span>'if w.lower()in highlights else html.escape(w)for w in words)
 parts.append(f'<div class="caption" id="{c["id"]}"><div>{markup}</div></div>')
parts.append(f'<audio id="master-audio" src="assets/audio/mix.wav" data-start="0" data-duration="{S["duration"]}" data-track-index="2" data-volume="1"></audio></div><script src="assets/vendor/gsap.min.js"></script><script>window.__timelines=window.__timelines||{{}};const DATA={json.dumps(S)};const GEOM={json.dumps(geom)};</script><script src="animation.js"></script></body></html>')
(P/'index.html').write_text('\n'.join(parts));(P/'asset-geometry.json').write_text(json.dumps(geom,indent=2));print('Built',len(S['actors']),'actors,',len(S['captions']),'captions')
