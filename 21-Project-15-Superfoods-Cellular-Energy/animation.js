(()=>{
const S=window.SHOW,tl=gsap.timeline({paused:true}),origins=[],guideProof=[];
const sel=(a,c)=>'#'+a.id+' '+c;
const point=(id,q)=>{const el=document.querySelector('#'+id+' .pose'),r=el.getBoundingClientRect();return[r.x+r.width*q[0],r.y+r.height*q[1]]};
for(const a of S.actors){
 const id='#'+a.id,travel=id+' .travel',pose=id+' .pose',exit=id+' .handoff';
 tl.set(id,{opacity:1},a.start);
 let from={x:0,y:0,scale:.96,opacity:0},d=.48;
 if(a.parent){
  tl.seek(a.start,false);const o=point(a.parent,a.anchor);from={x:o[0]-a.x,y:o[1]-a.y,scale:.075,opacity:0};d=.54;origins.push({id:a.id,parent:a.parent,time:a.start,origin:o,anchor:a.anchor,parentOpacity:getComputedStyle(document.getElementById(a.parent)).opacity});
 }else if(a.entry==='left')from.x=-340;else if(a.entry==='right')from.x=350;else if(a.entry==='high')from.y=-230;else if(a.entry==='low')from.y=230;
 if(a.entry==='first'){tl.set(travel,{opacity:1,x:0,y:0,scale:1},0);tl.fromTo(pose,{scale:.97},{scale:1.04,duration:.67,ease:'power2.out',immediateRender:false},0)}
 else{tl.fromTo(travel,from,{x:0,y:0,scale:1,opacity:1,duration:d,ease:a.parent?'power3.inOut':'power3.out',immediateRender:false},a.start);}
 for(const m of a.moves)tl.to(pose,{x:m.x-a.x,y:m.y-a.y,scale:m.scale,duration:m.d,ease:'power3.inOut'},m.t);
 if(a.end<53){tl.to(exit,{opacity:0,duration:.19,ease:'power2.out'},a.end-.265);tl.to(exit,{x:a.x<500?-115:115,y:35,duration:.31,ease:'power2.in'},a.end-.30)}
}
// Flow is traced through the actual illustrated lumen, stopping at the narrowing in the weak state.
for(const[id,t]of [['poor-circulation',14.27],['circulation-restored',22.28],['circulation-restored--return',42.78]]){
 const el=document.getElementById(id+'-flow'),n=el.getTotalLength();tl.set(el,{strokeDasharray:n,strokeDashoffset:n},0);tl.to(el,{opacity:.82,strokeDashoffset:0,duration:.58,ease:'none'},t);tl.to(el,{opacity:0,duration:.18},t+.60);
}
// Clock bells rotate about their real support contacts, once.
for(const[name,origin,sign]of [['left-bell','520 400',1],['right-bell','800 400',-1]]){
 const id='#morning-clock-'+name;tl.to(id,{rotation:sign*7,svgOrigin:origin,duration:.075,repeat:3,yoyo:true,ease:'sine.inOut'},4.65);
}
// Genuine native tissue halves close the central gap; repair points follow.
tl.to('#healing-tissue-left-half',{x:35,duration:.43,ease:'power2.inOut'},30.99);tl.to('#healing-tissue-right-half',{x:-35,duration:.43,ease:'power2.inOut'},30.99);
for(let j=0;j<4;j++)tl.to('#repair-'+j,{opacity:1,duration:.12},31.06+j*.07);
// Persistent shells with independent native-coordinate energy states.
for(let j=1;j<4;j++){tl.set('#weak-energy-fill-'+j,{opacity:1},16.96);tl.to('#weak-energy-fill-'+j,{opacity:0,duration:.16},17.34+j*.15)}
for(const id of ['stable-energy','stable-energy--summary'])for(let j=0;j<4;j++){
 const t=id.includes('summary')?46.16:34.72;tl.set('#'+id+'-cover-'+j,{opacity:1},id.includes('summary')?45.92:34.34);tl.to('#'+id+'-cover-'+j,{opacity:0,duration:.18},t+j*.15);
}
// Prebiotic delivery follows a real path into the illustrated lumen, then attached colony responds.
const path=document.getElementById('prebiotic-route'),lp=path.getTotalLength();tl.set(path,{opacity:0,strokeDasharray:lp,strokeDashoffset:lp},0);tl.set('#prebiotic-token',{opacity:0},0);tl.to(path,{opacity:1,strokeDashoffset:0,duration:.58,ease:'none'},38.17);tl.to('#prebiotic-token',{opacity:1,duration:.08},38.17);for(let j=0;j<18;j++){const q=path.getPointAtLength(lp*(j+1)/18);tl.to('#prebiotic-token',{attr:{cx:q.x,cy:q.y},duration:.58/18,ease:'none'},38.17+j*.58/18);}tl.to('#prebiotic-token',{opacity:0,duration:.14},38.75);tl.to(path,{opacity:0,duration:.16},38.84);
for(let j=0;j<5;j++){tl.fromTo('#gut-colony-colony-'+j,{opacity:0,scale:.65,transformOrigin:'50% 50%'},{opacity:1,scale:1,duration:.22,ease:'power2.out',immediateRender:false},38.46+j*.10)}
// Directional handoff connects oxygen transport to the vessel without colliding the artwork.
const op=document.getElementById('oxygen-route'),ol=op.getTotalLength();tl.set(op,{opacity:0,strokeDasharray:ol,strokeDashoffset:ol},0);tl.to(op,{opacity:.85,strokeDashoffset:0,duration:.33,ease:'none'},42.78);tl.to(op,{opacity:0,duration:.14},43.14);
// Calendar checks appear in sequence and hold; no repeated ticking on all7.
for(let j=0;j<7;j++)tl.to('#daily-calendar-day-'+j,{opacity:0,duration:.07},48.38+j*.105);
// Independent lid, motor dial and blades keep original native registration.
tl.to('#juicer-lid',{y:-90,rotation:-4,svgOrigin:'500 320',duration:.18,ease:'power2.out'},49.90);tl.to('#juicer-lid',{y:0,rotation:0,duration:.17,ease:'power2.in'},50.12);
tl.to('#juicer-dial',{rotation:38,svgOrigin:'489 1222',duration:.18,ease:'power2.out'},50.25);
tl.to('#juicer-blades',{rotation:720,svgOrigin:'490 815',duration:.85,ease:'power1.inOut'},50.29);
// Reactions are finite, with hands and held props kept coherent.
for(const[id,t]of [['lazy-accusation',9.77],['not-lazy',10.82],['healthy-hero',43.75],['protected-hero',44.94]]){tl.to('#'+id+' .pose',{scale:1.035,y:-12,duration:.14,ease:'power2.out'},t);tl.to('#'+id+' .pose',{scale:1,y:0,duration:.19,ease:'power2.inOut'},t+.16)}
// Caption handoffs are exact and deterministic.
for(const c of S.captions){tl.fromTo('#'+c.id,{opacity:0,y:14},{opacity:1,y:0,duration:c.start? .105:0,ease:'power2.out',immediateRender:false},c.start);tl.set('#'+c.id,{opacity:0},c.end)}
// Bake measured source tip registration at every frame. Native cane tip=(979,185).
const ease=gsap.parseEase('power3.out');for(const g of S.guides){
 const keys=[];for(let f=Math.floor(g.start*30);f<=Math.ceil(g.end*30);f++){
  const t=f/30;tl.seek(t,false);let q=g.targets[0];for(const z of g.targets)if(t>=z.t)q=z;
  const p=point(q.id,q.point),s=g.scale,enter=90*(1-ease(Math.max(0,Math.min(1,(t-g.start)/.26))));keys.push({t,x:p[0]-979*s,y:p[1]-185*s+enter,scale:s});guideProof.push({id:g.id,t,target:q.id,point:p});
 }
 tl.seek(0,false);if(keys.length){tl.set('#'+g.id,{x:keys[0].x,y:keys[0].y,scale:keys[0].scale},keys[0].t);for(let j=1;j<keys.length;j++)tl.to('#'+g.id,{x:keys[j].x,y:keys[j].y,scale:keys[j].scale,duration:1/30,ease:'none'},keys[j-1].t)}
 tl.to('#'+g.id,{opacity:1,duration:.20},g.start);tl.to('#'+g.id,{opacity:0,duration:.20},g.end-.20);
}
tl.pause(0);window.ORIGINS=origins;window.GUIDE_PROOF=guideProof;window.__timelines={main:tl};
})();
