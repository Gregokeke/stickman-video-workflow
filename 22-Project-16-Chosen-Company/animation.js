/* Narration-driven finite mechanisms. Every component inherits the actual native artwork transform. */
(()=>{const S=window.SHOW,A=Object.fromEntries(S.actors.map(a=>[a.id,a])),tl=gsap.timeline({paused:true}),origins=[],guideKeys=[];
const clamp=x=>Math.max(0,Math.min(1,x));
const feature=(id,q)=>{const a=A[id],b=a.bbox;return new DOMPoint(b[0]+q[0]*(b[2]-b[0]),b[1]+q[1]*(b[3]-b[1])).matrixTransform(document.getElementById('native-'+id).getScreenCTM())};
const emerge=[];
const endFade={
 'reserved':1.79,'passing-peers':2.53,'loner':3.00,'homebody':5.39,'loyalty':6.57,
 'helping':7.16,'best-friends':8.10,'social-host':10.57,'social-circle':11.47,'validation':11.48,
 'restless':14.01,'inner-thought':14.01,'hour-clock':14.04,'adrenal':15.84,'cortisol':15.84,
 'quiet-observer':17.55,'neural-net':18.30,'brain':18.69,'synapse':20.29,'acetylcholine':20.30,
 'windowseat':22.46,'deep-focus':22.91,'small-talk':24.55,'social-effort':25.03,
 'nerves':26.46,'peace-alone':28.95,'self-respect':30.55,'social-invite':31.49,
 'loneliness':32.04,'getting-dressed':33.93,'trousers':33.93,'doorway':36.19,'chosen-friend':35.99
};
for(const a of S.actors){const root='#'+a.id,o=`${a.x} ${a.y}`;for(const c of ['travel','pose','acting','exit'])tl.set(root+' .'+c,{svgOrigin:o},0);
 if(a.start===0){tl.set(root,{opacity:1},0);tl.fromTo(root+' .travel',{x:-35,scale:.97},{x:0,scale:1,duration:.35,ease:'power2.out',immediateRender:false},0)}else{tl.fromTo(root,{opacity:0},{opacity:1,duration:.13,ease:'power2.out',immediateRender:false},a.start);if(a.parent)emerge.push(a);else{let v={scale:.96,x:0,y:0};if(a.route==='left')v.x=-330;else if(a.route==='right')v.x=330;else if(a.route==='high')v.y=-175;else if(a.route==='depth'){v.scale=.75;v.y=78;v.x=32}else v.y=185;const vw=(a.bbox[2]-a.bbox[0])*a.scale*v.scale,vh=(a.bbox[3]-a.bbox[1])*a.scale*v.scale;v.x=Math.max(75+vw/2-a.x,Math.min(850-vw/2-a.x,v.x));v.y=Math.max(525+vh/2-a.y,Math.min(1495-vh/2-a.y,v.y));if(Math.abs(v.x)<48&&Math.abs(v.y)<48&&a.route!=='depth')v.y=70;if(a.enterFrom)v=a.enterFrom;tl.fromTo(root+' .travel',v,{x:0,y:0,scale:1,duration:a.enterDuration||.44,ease:a.route==='depth'?'power2.out':'power3.out',immediateRender:false},a.start)}}
 for(const m of a.moves)tl.to(root+' .pose',{x:m.x-a.x,y:m.y-a.y,scale:m.scale,duration:m.d,ease:'power2.inOut'},m.t);
 if(a.end<S.duration){const t=endFade[a.id]??a.end-.27;tl.to(root,{opacity:0,duration:.145,ease:'power2.out'},t);tl.to(root+' .exit',{x:a.route==='right'?-170:155,y:52,scale:.86,duration:.31,ease:'power2.out'},t-.04)}
}
function part(id,t,v,d=.25,ease='power2.inOut'){tl.to('#'+id,{...v,duration:d,ease},t)}
function react(id,t,v,d=.18){part(id+' .acting',t,v,d,'power2.out')}
function size(id){const b=A[id].bbox;return[b[2]-b[0],b[3]-b[1]]}
function native(id,p){const b=A[id].bbox;return[b[0]+p[0]*(b[2]-b[0]),b[1]+p[1]*(b[3]-b[1])]}
// Finite actor emphasis and local mechanics. Motion is authored on independent wrappers.
function settle(id, at, x, y, tilt, scale=1, d=.19){
 react(id,at,{x,y,rotation:tilt,scale},d);
 react(id,at+d+.055,{x:0,y:0,rotation:0,scale:1},d+.045);
}
settle('reserved',.73,-18,3,-3.2,1,.22);
settle('passing-peers',1.1,14,-3,1.3,1,.24);
settle('loner',2.18,0,5,0,1.018,.13);
settle('homebody',3.33,0,9,-.7,.992,.24);
settle('loyalty',5.27,0,-16,-1,1.03,.22);
settle('helping',6.43,12,-21,1.9,1.026,.19);
settle('best-friends',7.25,0,-14,1.5,1.042,.20);
settle('social-host',8.60,12,-14,2,1.032,.18);
settle('social-circle',9.59,5,-13,-1.4,1.02,.16);
settle('validation',10.55,-5,-12,-3,1.07,.16);
settle('restless',12.42,-10,11,-2,1.03,.20);
settle('inner-thought',13.20,0,-6,5,1.08,.22);
const clockPivot=native('hour-clock',[.5,.5]).join(' ');
tl.set(['#clock-minute','#clock-hour'],{svgOrigin:clockPivot},0);
part('clock-minute',13.68,{rotation:360},.48);
part('clock-hour',13.68,{rotation:30},.48);
settle('cortisol',15.34,0,-14,-2,1.06,.21);
settle('quiet-observer',16.34,4,-9,1.6,1.03,.21);
function draw(id, at, duration, strength=1){
 const node=document.getElementById(id), length=node.getTotalLength();
 tl.set(node,{strokeDasharray:length,strokeDashoffset:length},0);
 part(id,at,{opacity:strength,strokeDashoffset:0},duration,'power1.inOut');
 part(id,at+duration+.06,{opacity:0},.18,'power2.out');
}
draw('network-pulse',16.98,.46,.77);
settle('brain',17.95,0,-9,0,1.04,.20);

function place(id, parent, point, at, duration, scale=1, ease='power2.inOut'){
 const [x,y]=native(parent,point);
 part(id,at,{x,y,scale},duration,ease);
}
function prime(id,parent,point,scale){
 const [x,y]=native(parent,point);
 tl.set('#'+id,{x,y,scale},0);
}
prime('vesicle-release','synapse',[.33,.342],.82);
part('vesicle-release',18.94,{opacity:1},.18);
place('vesicle-release','synapse',[.48,.426],19.04,.28,1);
place('vesicle-release','synapse',[.49,.503],19.32,.12,.81,'power2.in');
part('vesicle-release',19.43,{opacity:0},.10);
const arrival=[[.471,.657],[.494,.660],[.507,.651],[.529,.657]];
for(let i=0;i<4;i++){
 const id='ach-'+i, t=19.40+i*.044;
 prime(id,'synapse',[.49,.533],.58);
 part(id,t,{opacity:1},.055);
 place(id,'synapse',[.49+(i-1.5)*.044,.585+i*.003],t,.14,.98,'power2.out');
 place(id,'synapse',arrival[i],t+.14,.20,1,'power2.inOut');
 part(id,19.94+i*.025,{opacity:0},.16);
}
part('contact',19.70,{opacity:.88},.13,'power2.out');
part('contact',19.93,{opacity:0},.21);
part('biology-note',18.70,{opacity:.86},.15);
part('biology-note',20.39,{opacity:0},.12);
settle('windowseat',20.97,0,-8,0,1.022,.25);
settle('deep-focus',22.28,1,12,-1.1,1.03,.24);
settle('small-talk',23.39,13,-7,1.25,1.026,.21);
settle('social-effort',24.59,-17,11,-3,1.08,.20);
draw('spine-pulse',25.38,.48,.9);
draw('left-pulse',25.51,.44,.7);
draw('right-pulse',25.57,.43,.52);
settle('peace-alone',27.51,0,-7,.4,1.028,.29);
settle('self-respect',29.10,0,-12,0,1.037,.20);
settle('social-invite',30.50,-11,-4,-1.5,1.023,.19);
settle('loneliness',31.42,0,10,-1,.98,.24);
settle('getting-dressed',32.91,8,-13,3,1.023,.18);
settle('trousers',33.62,0,7,-3,1.05,.14);
settle('doorway',34.43,9,-11,1.4,1.016,.17);
settle('chosen-friend',35.18,-8,-7,-1.6,1.043,.22);
settle('they-like-you',37.00,0,-16,1.6,1.032,.24);
// Source extraction is baked AFTER all native mechanical actions so CTMs include live movement.
for(const a of emerge){const d=a.enterDuration||.44,N=14,E=gsap.parseEase('power2.inOut');let first;for(let j=0;j<=N;j++){const t=a.start+j*d/N;tl.seek(t,false);const p=feature(a.parent,a.anchor),u=E(j/N),bend=Math.sin(Math.PI*u),v={x:(p.x-a.x)*(1-u)+bend*(a.x<450?-28:28),y:(p.y-a.y)*(1-u)-bend*52,scale:.075+.925*u};if(!j){first=p;tl.set('#'+a.id+' .travel',v,a.start)}else tl.to('#'+a.id+' .travel',{...v,duration:d/N,ease:'none'},a.start+(j-1)*d/N)}tl.seek(a.start,false);origins.push({id:a.id,parent:a.parent,time:a.start,point:[first.x,first.y],parentOpacity:+getComputedStyle(document.getElementById(a.parent)).opacity})}
for(const c of S.captions){tl.fromTo('#'+c.id,{opacity:0,y:12},{opacity:1,y:0,duration:c.start?.085:0,ease:'power2.out',immediateRender:false},c.start);tl.set('#'+c.id,{opacity:0},c.end)}
const E=gsap.parseEase('power3.out');
for(const g of S.guides){const keys=[];for(let f=Math.floor(g.start*30);f<=Math.ceil(g.end*30);f++){const t=f/30;tl.seek(t,false);let j=0;for(let k=0;k<g.targets.length;k++)if(t>=g.targets[k].t)j=k;const q=g.targets[j];let p=feature(q.id,q.p),scale=q.scale||g.scale;if(j&&t<q.t+.23){const old=g.targets[j-1],b=feature(old.id,old.p),u=E(clamp((t-q.t)/.23));p={x:b.x+(p.x-b.x)*u,y:b.y+(p.y-b.y)*u};scale=(old.scale||g.scale)+(scale-(old.scale||g.scale))*u}let tip=g.pose==='vertical'?[336,63]:g.pose==='down'?[37,1310]:[976,184];if(g.flip)tip=[1024-tip[0],tip[1]];const offset=(g.scale>.8?240:100)*(1-E(clamp((t-g.start)/.23)));keys.push({t,x:p.x-tip[0]*scale,y:p.y-tip[1]*scale+offset,scale:scale,target:q.id})}tl.seek(0,false);for(let j=0;j<keys.length;j++){const k=keys[j],sel='#'+g.id+' .guide-motion';if(!j)tl.set(sel,{x:k.x,y:k.y,scale:k.scale,svgOrigin:'0 0'},k.t);else tl.to(sel,{x:k.x,y:k.y,scale:k.scale,duration:1/30,ease:'none'},keys[j-1].t);guideKeys.push({...k,id:g.id})}tl.to('#'+g.id,{opacity:1,duration:.13},g.start);tl.to('#'+g.id,{opacity:0,duration:.14},g.end-.15)}
tl.pause(0);window.__timelines={main:tl};window.ORIGINS=origins;window.GUIDE_KEYS=guideKeys;window.seek=t=>{tl.pause(Math.max(0,Math.min(S.duration-.001,t)));return t};})();
