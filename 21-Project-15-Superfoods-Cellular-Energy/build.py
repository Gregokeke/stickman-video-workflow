from pathlib import Path
from PIL import Image
import json,html
P=Path(__file__).parent;S=json.loads((P/'storyboard.json').read_text());R=json.loads((P/'rig-components.json').read_text());inv={x['id']:x for x in json.loads((P/'asset-inventory.json').read_text())}
def esc(x):return html.escape(str(x),quote=True)
def shape(v,w,h):
 if isinstance(v,dict):
  x,y,rx,ry=v['ellipse'];return f'<ellipse cx="{x*w}" cy="{y*h}" rx="{rx*w}" ry="{ry*h}"/>'
 return '<polygon points="'+' '.join(f'{x*w},{y*h}' for x,y in v)+'"/>'
def art(a):
 key=a['asset'];meta=inv[key];w,h=meta['native'];uid=a['id'];src='assets/graphics/'+key+'.png';defs=[];pieces=[];cut=R.get(key,{}) if key in ['morning-clock','healing-tissue','juicer'] else {}
 if cut:
  shapes=''.join(shape(v,w,h) for v in cut.values());defs.append(f'<mask id="{uid}-base" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="white"/><g fill="black">{shapes}</g></mask>');base=f'<image href="{src}" width="{w}" height="{h}" mask="url(#{uid}-base)"/>'
  for name,v in cut.items():
   cid=uid+'-'+name;defs.append(f'<clipPath id="clip-{cid}">{shape(v,w,h)}</clipPath>');piece=f'<g class="part part-{name}" id="{cid}"><image href="{src}" width="{w}" height="{h}" clip-path="url(#clip-{cid})"/></g>';pieces.append(f'<g clip-path="url(#clip-{cid})">{piece}</g>' if name=='blades' else piece)
 else:base=f'<image href="{src}" width="{w}" height="{h}"/>'
 extra=''
 if key=='weak-energy':
  for j in range(1,4):extra+=f'<rect class="weak-fill" id="{uid}-fill-{j}" x="{414+j*99}" y="994" width="78" height="76" rx="17" fill="#ED0B10"/>'
 if key=='stable-energy':
  for j,y in enumerate([302,458,615,771]):extra+=f'<rect class="battery-cover" id="{uid}-cover-{j}" x="482" y="{y}" width="470" height="134" rx="46" fill="#101010"/>'
 if key=='daily-calendar':
  for j in range(7):
   x=417+j*134;y=593-j*3
   extra+=f'<polygon class="day-cover" id="{uid}-day-{j}" points="{x-8},{y-10} {x+109},{y-13} {x+109},{y+109} {x-8},{y+113}" fill="#fff"/>'
 if key in ['poor-circulation','circulation-restored']:
  stop=.50 if key=='poor-circulation' else .86
  extra+=f'<path id="{uid}-flow" d="M {w*.16} {h*.55} C {w*.35} {h*.56} {w*.64} {h*.53} {w*stop} {h*.53}" fill="none" stroke="white" stroke-width="{w*.012}" stroke-linecap="round" opacity="0"/>'
 if key=='gut-colony':
  # Additional independently moving native bacteria; no new illustration count.
  for j,(cx,cy) in enumerate([(.18,.31),(.32,.37),(.48,.36),(.65,.38),(.81,.33)]):
   cid=f'{uid}-colony-{j}';defs.append(f'<clipPath id="clip-{cid}"><ellipse cx="{cx*w}" cy="{cy*h}" rx="{w*.052}" ry="{h*.047}"/></clipPath>');extra+=f'<g id="{cid}" class="colony-new"><image href="{src}" width="{w}" height="{h}" clip-path="url(#clip-{cid})"/></g>'
 if key=='healing-tissue':
  extra+=''.join(f'<circle id="repair-{j}" cx="{w*.5}" cy="{h*(.29+j*.045)}" r="{w*.008}" fill="#ED0B10" stroke="#101010" stroke-width="3" opacity="0"/>' for j in range(4))
 if key=='juicer':
  # A quiet red substrate under moving blade mask avoids transparent holes.
  base=f'<rect x="{w*.34}" y="{h*.492}" width="{w*.29}" height="{h*.078}" fill="#ED0B10"/>'+base
 return f'<svg class="native" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>'+''.join(defs)+'</defs>'+base+''.join(pieces)+extra+'</svg>'
actors=[]
for a in S['actors']:
 m=inv[a['asset']];bx,by,br,bb=m['ink_bounds'];bw=br-bx;bh=bb-by;fit=a['h']/bh if a['h'] else a['w']/bw;a.update(w=bw*fit,h=bh*fit,fit=fit,native=m['native'],bounds=m['ink_bounds']);x=a['x']-a['w']/2;y=a['y']-a['h']/2
 actors.append(f'<div class="actor" id="{a["id"]}" style="left:{x}px;top:{y}px;width:{a["w"]}px;height:{a["h"]}px"><div class="handoff"><div class="travel"><div class="pose"><div class="native-fit" style="left:{-bx*fit}px;top:{-by*fit}px;transform:scale({fit})">{art(a)}</div></div></div></div></div>')
for g in S['guides']:actors.append(f'<div class="guide" id="{g["id"]}"><img id="{g["id"]}-art" src="assets/graphics/instructor-diagonal.png" width="1024" height="1536" data-start="{g["start"]}" data-duration="{g["end"]-g["start"]}"></div>')
# Editable diagram accents are subordinate to the ImageGen illustrations.
mechanism='''<svg id="mechanisms" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="prebiotic-route" d="M460 790 C460 835 425 850 470 950" fill="none" stroke="#101010" stroke-width="9" stroke-linecap="round"/><circle id="prebiotic-token" cx="460" cy="790" r="15" fill="#ED0B10" stroke="#101010" stroke-width="4"/><path id="oxygen-route" d="M475 905 C475 1000 425 1050 465 1135" fill="none" stroke="#101010" stroke-width="7" stroke-linecap="round"/></svg>'''
# Exact source-word caption partition; selective emphasis from meaningful subjects.
keys={'TIRED','FOCUS?','EXHAUSTED','UNDERPERFORMING','CELLULAR','LAZY?','NOT.','STRESS.','CIRCULATION,','IMMUNE','ENERGY','GINGER.','LEMON.','C','ACEROLA.','HEALING.','APPLE.','FIBER','SUGAR','AGAVE.','PREBIOTICS','BACTERIA.','CAYENNE','OXYGEN','HEALTHY','STABLE','SUPERFOODS','DAILY,','JUICE'}
caps=[]
for c in S['captions']:
 text=' '.join(f'<span class="accent">{esc(w.upper())}</span>' if w.upper() in keys else esc(w.upper()) for w in c['text'].split());caps.append(f'<div class="caption" id="{c["id"]}">{text}</div>')
css='''@font-face{font-family:Caption;src:url(assets/fonts/caption-bold.ttf)}*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:white}#main{position:relative;width:1080px;height:1920px;background:#fff;overflow:hidden}.edge-shadow{position:absolute;inset:-20px;box-shadow:inset 95px 0 120px -40px #0009,inset -95px 0 120px -40px #0009,inset 0 65px 95px -40px #0006,inset 0 -65px 95px -40px #0006;z-index:80;pointer-events:none}.actor{position:absolute;opacity:0;z-index:10}.handoff,.travel,.pose{width:100%;height:100%;position:relative;transform-origin:50% 50%}.native-fit{position:absolute;transform-origin:0 0}.native{overflow:visible;filter:drop-shadow(-10px 14px 9px #0002)}.caption{position:absolute;left:105px;top:234px;width:790px;max-height:235px;font-family:Caption,sans-serif;font-size:64px;font-style:italic;font-weight:900;line-height:1.1;text-align:center;color:#101010;opacity:0;z-index:100}.accent{color:#DE0B13}.guide{position:absolute;left:0;top:0;width:1024px;height:1536px;transform-origin:0 0;opacity:0;z-index:45;filter:drop-shadow(-8px 12px 8px #0002)}#mechanisms{position:absolute;left:0;top:0;z-index:30;pointer-events:none}#safe-guide{position:absolute;inset:0;width:1080px;height:1920px;z-index:200;opacity:0;pointer-events:none}'''
(P/'index.html').write_text('<!doctype html><html><head><meta charset="utf-8"><title>Superfoods — Cellular Energy</title><style>'+css+'</style></head><body><div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="53">'+''.join(actors)+mechanism+''.join(caps)+'<div class="edge-shadow"></div><img id="safe-guide" src="assets/references/red-zone-canvas.png"><audio id="audio-master" data-start="0" data-duration="53" data-track-index="99" src="audio/mix.wav"></audio></div><script src="assets/vendor/gsap.min.js"></script><script>window.__timelines=window.__timelines||{};window.SHOW='+json.dumps(S,separators=(',',':'))+';</script><script src="animation.js"></script></body></html>')
(P/'storyboard-built.json').write_text(json.dumps(S,indent=2));print('Built',len(S['actors']),'actors')
