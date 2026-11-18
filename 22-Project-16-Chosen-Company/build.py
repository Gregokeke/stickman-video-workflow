"""Build the portable SVG and GSAP composition from the art direction and local assets."""
import csv
import html
import json
from pathlib import Path

P = Path(__file__).resolve().parent
T = 1144 / 30
R = json.loads((P / 'rigging.json').read_text())
caps = json.loads((P / 'captions.json').read_text())
defs = []
actors = []
origin = {
    'validation': ('social-circle', [.43,.30]),
    'inner-thought': ('restless',[.60,.19]),
    'cortisol': ('adrenal',[.66,.12]),
    'neural-net': ('quiet-observer',[.59,.135]),
    'synapse': ('brain',[.65,.45]),
    'acetylcholine': ('synapse',[.49,.58]),
    'social-effort': ('small-talk',[.76,.17]),
    'trousers': ('getting-dressed',[.50,.56]),
}
def move(t, x, y, scale, duration=.34):
    return dict(t=t,x=x,y=y,scale=scale,d=duration)
moves = {
    'reserved':[move(.39,254,1110,.77,.46),move(1.48,320,1065,.85,.39)],
    'passing-peers':[move(1.47,680,718,.76,.49)],
    'loner':[move(2.40,232,1260,.52,.41)],
    'homebody':[move(3.15,471,1007,1.40,.55),move(4.60,267,1137,1.00,.45)],
    'loyalty':[move(5.33,520,963,1.30,.45),move(5.86,691,805,.80,.43)],
    'helping':[move(6.70,263,1347,.67,.37)],
    'best-friends':[move(7.23,470,984,1.13,.49)],
    'social-host':[move(8.72,270,1018,.66,.42),move(10.19,255,903,.51,.42)],
    'social-circle':[move(10.43,346,1171,1.12,.44)],
    'validation':[move(10.85,660,828,1.10,.46)],
    'restless':[move(12.52,310,1112,.80,.45)],
    'adrenal':[move(14.72,275,951,.94,.40)],
    'quiet-observer':[move(16.18,268,1100,.79,.43),move(17.16,245,1068,.74,.38)],
    'neural-net':[move(17.48,680,723,.75,.38)],
    'brain':[move(18.15,250,745,.59,.43)],
    'synapse':[move(19.48,378,969,.98,.35)],
    'windowseat':[move(20.72,470,1027,1.04,.53),move(21.58,235,1108,.61,.40)],
    'deep-focus':[move(22.47,469,1042,1.38,.48)],
    'small-talk':[move(23.71,265,1246,.64,.45)],
    'social-effort':[move(24.62,467,966,1.11,.43)],
    'nerves':[move(25.42,383,874,.90,.42)],
    'peace-alone':[move(27.56,471,1045,1.08,.43),move(28.26,275,1175,.68,.48)],
    'self-respect':[move(29.02,473,1022,1.16,.45),move(29.76,272,1073,.91,.38)],
    'social-invite':[move(30.48,655,1002,.98,.36),move(31.32,676,903,.86,.40)],
    'loneliness':[move(31.56,471,1029,1.14,.44)],
    'getting-dressed':[move(33.10,305,1100,.89,.40)],
    'doorway':[move(34.43,300,1020,.73,.40),move(35.69,202,1236,.51,.42)],
    'chosen-friend':[move(35.38,663,1115,1.00,.39)],
    'they-like-you':[move(36.43,470,1036,1.22,.46)],
}
for row in csv.DictReader((P/'storyboard.csv').open()):
    identity=row['illustration']
    rig=R[identity]
    l,t,r,b=rig['bbox']
    center=[(l+r)/2,(t+b)/2]
    scale=min(float(row['max_width'])/(r-l),float(row['max_height'])/(b-t))
    parent,anchor=origin.get(identity,(None,None))
    start,end=float(row['start']),float(row['end'])
    if identity=='they-like-you':end=T
    if identity in {'adrenal','brain','restless','social-circle','quiet-observer','synapse','small-talk'}:
        end=max(end, max((float(o['start'])+.40 for o in csv.DictReader((P/'storyboard.csv').open()) if origin.get(o['illustration'],(None,))[0]==identity), default=0))
    actors.append(dict(id=identity,start=start,end=end,x=int(row['center_x']),y=int(row['center_y']),scale=scale,bbox=rig['bbox'],
      nativeCenter=center,parent=parent,anchor=anchor,moves=moves.get(identity,[]),route=row['entry'],action=row['action'],
      enterDuration=.47 if not parent else .43))
assert len(actors)==34
assert sum(a['start']<30 for a in actors)==27

def png(name, identity=''):
    q=R[name]
    return f'<image id="{identity}" href="assets/graphics/{name}.png" width="{q["width"]}" height="{q["height"]}"/>'

def piece(name, identity, width):
    q=R[name]
    l,t,r,b=q['bbox']
    if name=='transmitter':
        cx=l+(r-l)*.746
        cy=t+(b-t)*.494
        rad=(r-l)*.122
        s=width/(2*rad)
        clip=f'{identity}-clip'
        defs.append(f'<clipPath id="{clip}"><circle cx="{cx}" cy="{cy}" r="{rad}"/></clipPath>')
        art=f'<g clip-path="url(#{clip})">{png(name,identity+"-art")}</g>'
    else:
        cx,cy=(l+r)/2,(t+b)/2
        s=width/(r-l)
        art=png(name,identity+'-art')
    return f'<g id="{identity}" opacity="0"><g transform="scale({s}) translate({-cx} {-cy})">{art}</g></g>'

def native_art(actor):
    identity=actor['id']
    l,t,r,b=actor['bbox']
    width,height=r-l,b-t
    def pt(x,y):return l+x*width,t+y*height
    def path(identity,points,stroke,weight):
        d='M'+' L'.join(f'{x} {y}' for x,y in [pt(*v) for v in points])
        return f'<path id="{identity}" d="{d}" stroke="{stroke}" stroke-width="{width*weight}" stroke-linejoin="round" stroke-linecap="round" fill="none" opacity="0"/>'
    art=png(identity,identity+'-image')
    if identity=='hour-clock':
        x,y=pt(.50,.50)
        for name,length,weight,shade in [('minute',.323,.022,'#141414'),('hour',.215,.034,'#de0b13')]:
            art+=f'<g id="clock-{name}"><path d="M{x} {y+height*.04}V{y-height*length}" stroke="{shade}" stroke-width="{width*weight}" stroke-linecap="round"/></g>'
        art+=f'<circle cx="{x}" cy="{y}" r="{width*.029}" fill="#171717"/>'
    if identity=='synapse':
        art+=piece('vesicle','vesicle-release',width*.106)
        for i in range(4):
            art+=piece('transmitter',f'ach-{i}',width*.032)
        x,y=pt(.49,.697)
        art+=f'<ellipse id="contact" cx="{x}" cy="{y}" rx="{width*.075}" ry="{height*.079}" fill="none" stroke="#ffe2dc" stroke-width="{width*.012}" opacity="0"/>'
    if identity=='neural-net':
        art+=path('network-pulse',[(.21,.309),(.31,.317),(.45,.329),(.55,.334),(.66,.343),(.77,.344)],'#fff6ed',.014)
    if identity=='nerves':
        art+=path('spine-pulse',[(.495,.285),(.497,.374),(.501,.462),(.516,.556),(.515,.574)],'#ffffff',.019)
        art+=path('left-pulse',[(.498,.369),(.411,.375),(.347,.415),(.281,.484),(.209,.552),(.148,.588)],'#fff0e7',.013)
        art+=path('right-pulse',[(.498,.369),(.604,.377),(.664,.426),(.717,.488),(.794,.549),(.88,.588)],'#fff0e7',.013)
    return art

art=[]
for q in actors:
    cx,cy=q['nativeCenter']
    aid=q['id']
    art.append(f'<g class="actor" id="{aid}" opacity="0"><g class="exit"><g class="travel"><g class="pose"><g class="acting"><g id="native-{aid}" transform="translate({q["x"]} {q["y"]}) scale({q["scale"]}) translate({-cx} {-cy})">{native_art(q)}</g></g></g></g></g></g>')

def guide(identity,start,end,pose,scale,targets,flip=False):
    return dict(id=identity,start=start,end=end,pose=pose,scale=scale,flip=flip,
        targets=[dict(t=t,id=asset,p=p) for t,asset,p in targets])
guides=[
    guide('guide-adrenal',14.49,15.01,'diagonal',.53,[(14.49,'adrenal',[.64,.16])],True),
    guide('guide-cortisol',15.01,15.91,'vertical',.96,[(15.01,'cortisol',[.46,.48])],True),
    guide('guide-synapse-upper',18.94,19.54,'down',.46,[(18.94,'synapse',[.74,.37])]),
    guide('guide-synapse-lower',19.54,20.35,'vertical',1.00,[(19.54,'synapse',[.50,.69])]),
    guide('guide-nerve',25.70,26.47,'diagonal',.62,[(25.70,'nerves',[.56,.49])],True),
]
presenters=[]
for g in guides:
    transform='translate(1024 0) scale(-1 1)' if g['flip'] else ''
    presenters.append(f'<g id="{g["id"]}" opacity="0"><g class="guide-motion"><g transform="{transform}">{png("instructor-"+g["pose"],g["id"]+"-art")}</g></g></g>')
accent=set('friends loners homebodies loyal butterflies collect pacifiers thoughts hour stress introverts wired acetylcholine quiet solitude focus fake drains nervous peace self-respect loneliness homebody real pants genuinely'.split())
rendered_captions=[]
for c in caps:
    phrase=' '.join(f'<span class="{"em" if w.lower().strip(".,?!") in accent else "plain"}">{html.escape(w.upper())}</span>' for w in c['text'].split())
    rendered_captions.append(f'<div class="caption" id="{c["id"]}">{phrase}</div>')

data=dict(duration=T,actors=actors,guides=guides,captions=caps,principal_illustrations=34,component_assets=['vesicle','transmitter'])
(P/'storyboard.json').write_text(json.dumps(data,indent=2))
page="""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Chosen Company</title>
<style>
@font-face{font-family:Caption;src:url('assets/fonts/caption-bold.ttf')}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#fff}
#main{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff}
svg{position:absolute;inset:0;width:1080px;height:1920px}
.actor .acting{filter:drop-shadow(-4px 7px 6px #0002)}
.caption{position:absolute;left:102px;top:243px;width:794px;text-align:center;font:italic 61px/1.115 Caption,Arial,sans-serif;letter-spacing:-1.15px;color:#101010;opacity:0;z-index:5}
.em{color:#de0b13}
.note{position:absolute;left:102px;top:471px;width:794px;text-align:center;font:700 27px/1.25 Caption,Arial,sans-serif;letter-spacing:.065em;color:#555;opacity:0;z-index:5}
.edge-shadow{position:absolute;inset:-20px;z-index:3;pointer-events:none;box-shadow:inset 95px 0 120px -40px #0009,inset -95px 0 120px -40px #0009,inset 0 65px 95px -40px #0006,inset 0 -65px 95px -40px #0006}
</style></head><body>
<div id="main" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="TOTAL">
<svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"><defs>DEFS</defs>ART PRESENTERS</svg>
CAPTIONS<div class="note" id="biology-note">SIGNALING SCHEMATIC</div><div class="edge-shadow"></div>
<audio class="clip" id="mix" src="assets/audio/mix.wav" data-start="0" data-duration="TOTAL" data-track-index="0"></audio></div>
<script src="assets/vendor/gsap.min.js"></script><script>window.__timelines=window.__timelines||{};window.SHOW=DATA;</script><script src="animation.js"></script></body></html>"""
for token,value in [('TOTAL',str(T)),('DEFS',''.join(defs)),('ART',''.join(art)),('PRESENTERS',''.join(presenters)),('CAPTIONS',''.join(rendered_captions)),('DATA',json.dumps(data))]:
    page=page.replace(token,value)
(P/'index.html').write_text(page)
print(f'Built {len(actors)} principal illustrations and {len(caps)} captions.')
