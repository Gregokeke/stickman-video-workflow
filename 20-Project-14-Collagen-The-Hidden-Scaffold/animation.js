const tl=gsap.timeline({paused:true});window.__timelines={main:tl};
const actorMap=Object.fromEntries(DATA.actors.map(a=>[a.id,a])),origins=[];
const routes={left:[-330,25,.91],right:[330,20,.92],high:[0,-215,.98],low:[0,210,.90]};
function feature(id,point,part){const e=document.getElementById(part?'part-'+id+'-'+part:'native-'+id),g=GEOM[id],b=g.bbox;let x=b[0]+point[0]*(b[2]-b[0]),y=b[1]+point[1]*(b[3]-b[1]);if(id==='facial-mesh'){const z=+document.getElementById('mesh-displacement').getAttribute('scale');x-=z*(128/255-.5);y+=z*(.5-(128/255)*Math.abs(2*point[0]-1))}const p=new DOMPoint(x,y).matrixTransform(e.getScreenCTM());return[p.x,p.y]}
for(const a of DATA.actors){
 const root='#'+a.id,tr=root+' .travel',pose=root+' .pose',act=root+' .acting',origin=`${a.cx} ${a.cy}`;
 tl.set([tr,pose,act,root+' .exit'],{svgOrigin:origin},0);
 let from={x:0,y:0,scale:1},d=.46;
 if(a.parent){tl.seek(a.start,false);const p=feature(a.parent,a.anchor);from={x:p[0]-a.cx,y:p[1]-a.cy,scale:.065};d=a.enter_duration||.50;origins.push({id:a.id,parent:a.parent,t:a.start,point:p,parent_opacity:+getComputedStyle(document.getElementById(a.parent)).opacity})}
 else{const q=routes[a.route]||routes.right,G=GEOM[a.id];from={x:q[0],y:q[1],scale:a.route==='high'?.84:q[2]};const clamp=(v,lo,hi)=>Math.max(lo,Math.min(hi,v));from.x=clamp(from.x,105-a.cx+G.visible_width*from.scale/2,845-a.cx-G.visible_width*from.scale/2);if(Math.abs(from.x)<120&&['left','right'].includes(a.route))from.y=130;from.y=clamp(from.y,520-a.cy+G.visible_height*from.scale/2,1605-a.cy-G.visible_height*from.scale/2)}
 if(a.enter_from)from=a.enter_from;
 if(a.start===0){from={x:-40,y:10,scale:.96};tl.set(root,{opacity:1},0)}else tl.fromTo(root,{opacity:0},{opacity:1,duration:a.parent?.14:.10,ease:'power2.out',immediateRender:false},a.start);
 tl.fromTo(tr,from,{x:0,y:0,scale:1,duration:d,ease:a.parent?'power3.inOut':a.route==='high'?'expo.out':'power3.out',immediateRender:false},a.start);
 for(const m of a.moves)tl.to(pose,{x:m.x,y:m.y,scale:m.scale,duration:m.d,ease:'power3.inOut'},m.t);
 if(a.end<DATA.duration){const G=GEOM[a.id],m=a.moves.at(-1)||{x:0,y:0,scale:1},k=m.scale*.88,cx=a.cx+m.x*.88,cy=a.cy+m.y*.88,clamp=(v,lo,hi)=>Math.max(lo,Math.min(hi,v));const ex=clamp(cx+(a.cx<500?-100:100),105+G.visible_width*k/2,845-G.visible_width*k/2)-cx,ey=clamp(cy+40,520+G.visible_height*k/2,1605-G.visible_height*k/2)-cy;tl.fromTo(root,{opacity:1},{opacity:0,duration:.12,ease:'power2.out',immediateRender:false},a.end-.035);tl.to(root+' .exit',{x:ex,y:ey,scale:.88,duration:.30,ease:'power2.inOut'},a.end-.035)}
}
function delta(id,x,y){const b=GEOM[id].bbox;return[x*(b[2]-b[0]),y*(b[3]-b[1])]}
function accent(id,t,values,d=.2){tl.to('#'+id+' .acting',{...values,duration:d,ease:'power2.out'},t)}
function draw(id,t,d=.4){const e=document.getElementById(id),l=e.getTotalLength();tl.set(e,{opacity:0,strokeDasharray:l,strokeDashoffset:l},0);tl.set(e,{opacity:1},t);tl.to(e,{strokeDashoffset:0,duration:d,ease:'power2.inOut'},t)}
function part(id,name,t,v,d=.35){tl.to('#part-'+id+'-'+name,{...v,duration:d,ease:'power3.inOut'},t)}
accent('worried',3.22,{rotation:-2,scale:1.025},.16);accent('worried',3.58,{rotation:0,scale:1},.25);
accent('relax',4.92,{rotation:1.5},.25);accent('relax',5.32,{rotation:0},.2);
draw('afterlife-slash',6.91,.32);
accent('collagen-body',8.80,{scaleY:.98},.25);accent('collagen-body',9.14,{scaleY:1},.25);
for(const[name,t]of[['upper',11.48],['middle',11.62],['lower',11.76]]){const q=delta('collagen-mesh',0,.055);tl.set('#part-collagen-mesh-'+name,{opacity:.18,y:q[1]},0);tl.to('#part-collagen-mesh-'+name,{opacity:1,y:0,duration:.30,ease:'power2.out'},t)}
// Tooth root and tissue layers separate as a cutaway, not detached character parts.
part('mouth-section','crown',12.98,{y:-20},.25);part('mouth-section','root',13.05,{y:10},.25);
const gumD=delta('spongy-gum',0,.055);part('spongy-gum','surface',15.26,{y:gumD[1]},.20);part('spongy-gum','porous',15.26,{scaleY:.94,svgOrigin:`${GEOM['spongy-gum'].native[0]/2} ${GEOM['spongy-gum'].native[1]*.7}`},.20);
part('spongy-gum','surface',15.52,{y:0},.20);part('spongy-gum','porous',15.52,{scaleY:1},.20);
// Measured brush head contacts the actual upper gum feature. Separate acting and travel.
tl.seek(16.43,false);{const q=feature('spongy-gum',[.63,.085]),p=feature('brush-head',[.86,.16]);tl.to('#brush-head .acting',{x:q[0]-p[0],y:q[1]-p[1],duration:.25,ease:'power3.inOut'},16.43);tl.to('#brush-head .acting',{x:q[0]-p[0]-22,y:q[1]-p[1]+3,duration:.14,ease:'sine.inOut',repeat:1,yoyo:true},16.68)}
draw('surface-slit',17.66,.20);for(let i=0;i<3;i++){const q=delta('surface-vessel',0,-.16);tl.fromTo('#gum-bead'+i,{opacity:0,x:0,y:0,scale:.4},{opacity:1,x:i*8,y:q[1],scale:1,duration:.28,ease:'power2.out',immediateRender:false},17.85+i*.11);tl.to('#gum-bead'+i,{opacity:0,duration:.14},18.35+i*.03)}
for(let i=0;i<5;i++){const q=delta('capillary',.70,0),t=21.10+i*.13;tl.fromTo('#lumen-cell'+i,{opacity:0,x:0},{opacity:1,duration:.06,immediateRender:false},t);tl.to('#lumen-cell'+i,{x:q[0],duration:.63,ease:'none'},t);tl.to('#lumen-cell'+i,{opacity:0,duration:.08},t+.55)}
const peel=delta('vessel-sleeve',0,.22);part('vessel-sleeve','upper',22.90,{y:-peel[1]},.36);part('vessel-sleeve','lower',22.90,{y:peel[1]},.36);
part('vessel-sleeve','label',22.90,{y:peel[1]*1.2},.36);
// A bounded bump reaction; actual hand/table contact remains illustrated together.
accent('arm-bump',24.32,{x:14,rotation:1.2},.12);accent('arm-bump',24.45,{x:-6,rotation:-.5},.12);accent('arm-bump',24.58,{x:0,rotation:0},.14);
// RBCs take the true lumen to the illustrated breach, then leave through that breach.
// Move the label down to open a clean lower path without traversing text.
for(let i=0;i<5;i++){const t=25.46+i*.11,dx=delta('ruptured-vessel',.30,0)[0],dy=delta('ruptured-vessel',0,.35)[1],ey=delta('ruptured-vessel',0,.60)[1],el='#escape-cell'+i;tl.fromTo(el,{opacity:0,x:0,y:0},{opacity:1,duration:.07,immediateRender:false},t);tl.to(el,{x:dx,y:0,duration:.18,ease:'none'},t);tl.to(el,{x:dx,y:dy,duration:.16,ease:'power2.in'},t+.18);tl.to(el,{x:dx,y:ey,duration:.18,ease:'power1.out'},t+.34);tl.to(el,{opacity:0,duration:.11},t+.44)}
// Continuous mesh deformation holds side attachment zones while bowing the middle.
tl.to('#mesh-displacement',{attr:{scale:260},duration:.58,ease:'power3.inOut'},29.66);
accent('sagging-face',31.03,{y:8,rotation:1.2},.20);accent('sagging-face',31.32,{y:0,rotation:0},.23);
for(let i=0;i<3;i++)draw('crease'+i,32.19+i*.055,.24);
// Secretion is a separate bundle in the cell's outlet coordinate system.
const fx=delta('fibroblast',-.13,0);tl.set('#part-fibroblast-strand',{x:fx[0],opacity:0},0);tl.to('#part-fibroblast-strand',{x:0,opacity:1,duration:.40,ease:'power3.out'},35.10);
// Three peptide chains converge to the assembled collagen only after cofactor arrival.
const gather=delta('peptides',0,.12)[1];part('peptides','upper',34.64,{y:gather},.28);part('peptides','lower',34.64,{y:-gather},.28);
tl.set('#basin-bead',{opacity:0},0);tl.to('#basin-bead',{opacity:1,duration:.06},.56);tl.to('#basin-bead',{y:delta('brushing-hook',0,.055)[1],duration:.34,ease:'power2.in'},.56);tl.to('#basin-bead',{opacity:0,duration:.10},.90);
accent('acerola',36.50,{rotation:-3,scale:1.025},.20);accent('acerola',36.78,{rotation:0,scale:1},.20);
const close=delta('reinforced-vessel',0,.10);tl.set('#part-reinforced-vessel-upper',{y:-close[1]},0);tl.set('#part-reinforced-vessel-lower',{y:close[1]},0);part('reinforced-vessel','upper',39.72,{y:0},.40);part('reinforced-vessel','lower',39.72,{y:0},.40);
draw('repair-underlay',41.99,.34);draw('repair-bridge',41.99,.34);
for(let i=0;i<5;i++){const q=delta('repair-cell',.07,-.50),t=41.66+i*.06;tl.fromTo('#repair-vesicle'+i,{opacity:0,x:0,y:0},{opacity:1,duration:.05,immediateRender:false},t);tl.to('#repair-vesicle'+i,{x:q[0],y:q[1],duration:.43,ease:'power2.inOut'},t);tl.to('#repair-vesicle'+i,{opacity:0,duration:.08},t+.36)}
for(let i=0;i<5;i++){const el='#immune-activation'+i,t=43.98+i*.055;tl.fromTo(el,{opacity:0,scale:.5},{opacity:.85,scale:1,duration:.12,ease:'power2.out',immediateRender:false},t);tl.to(el,{opacity:0,duration:.20},t+.24)}
accent('shield',44.76,{scale:1.06},.16);accent('shield',44.99,{scale:1},.16);
// Actual pieces detach from several sides; no opacity dissolve on body or debris.
const crumble=[{t:47.46,x:-120,y:240,r:-22,p:[100,550]},{t:47.56,x:50,y:260,r:24,p:[885,520]},{t:47.64,x:-115,y:300,r:-31,p:[295,935]},{t:47.74,x:200,y:300,r:20,p:[690,1280]}];
for(let i=0;i<crumble.length;i++){const q=crumble[i],el='#crumb-fragment-'+i;tl.set(el,{svgOrigin:q.p.join(' ')},0);tl.to(el,{x:q.x*.22,y:-18,rotation:q.r*.20,duration:.10,ease:'power2.out'},q.t);tl.to(el,{x:q.x,y:q.y,rotation:q.r,scale:1.08,duration:.60,ease:'power2.in'},q.t+.10)}
accent('crumbling-despair',47.44,{rotation:-3.5,y:-5},.25);accent('crumbling-despair',47.82,{rotation:-1.5,y:0},.34);
// Actual moving target matrices are sampled at every frame and baked as linear keys.
const baked=[],E=gsap.parseEase('power3.out'),clamp=x=>Math.max(0,Math.min(1,x));
for(const g of DATA.guides){let previous=null;
 for(let f=Math.floor(g.start*30);f<=Math.ceil(g.end*30);f++){
  const t=f/30;tl.seek(t,false);let j=0;for(let k=0;k<g.targets.length;k++)if(t>=g.targets[k].t)j=k;const q=g.targets[j];let p=feature(q.id,q.point,q.part),scale=q.scale||g.scale;
  if(j&&t<q.t+.20){const old=g.targets[j-1],b=feature(old.id,old.point,old.part),u=E(clamp((t-q.t)/.12));p=[b[0]+(p[0]-b[0])*u,b[1]+(p[1]-b[1])*u];scale=(old.scale||g.scale)+(scale-(old.scale||g.scale))*u}
  const enter=50*(1-E(clamp((t-g.start)/.16))),exit=40*E(clamp((t-(g.end-.12))/.12));
  baked.push({id:g.id,t,x:p[0]-g.tip[0]*scale,y:p[1]-g.tip[1]*scale+enter+exit,scale});
 }
}
tl.seek(0,false);
for(const g of DATA.guides){const keys=baked.filter(k=>k.id===g.id),sel='#'+g.id+' .guide-motion';if(keys.length){let k=keys[0];tl.set(sel,{x:k.x,y:k.y,scale:k.scale,svgOrigin:'0 0'},k.t);for(let i=1;i<keys.length;i++){k=keys[i];tl.fromTo(sel,{x:keys[i-1].x,y:keys[i-1].y,scale:keys[i-1].scale},{x:k.x,y:k.y,scale:k.scale,duration:k.t-keys[i-1].t,ease:'none',immediateRender:false},keys[i-1].t)}}tl.to('#'+g.id,{opacity:1,duration:.10},g.start);tl.to('#'+g.id,{opacity:0,duration:.10},g.end-.12)}
for(const c of DATA.captions){if(c.start===0)tl.set('#'+c.id,{opacity:1},0);else tl.fromTo('#'+c.id,{opacity:0,y:14},{opacity:1,y:0,duration:.11,ease:'power2.out',immediateRender:false},c.start);tl.set('#'+c.id,{opacity:0},c.end)}
window.EMERGENCE_PROOF=origins;window.GUIDE_KEYS=baked;tl.pause(0);gsap.set('#c0',{opacity:1});
