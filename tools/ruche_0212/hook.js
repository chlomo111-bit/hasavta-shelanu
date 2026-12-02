// Ruche 26.11 soir : בננה = ברי
try{localStorage.setItem('kaveret_ev50','1');localStorage.setItem('kaveret_ev100','1')}catch(e){}
started=true;introT=END;document.getElementById('gate').hidden=true;document.getElementById('skip').hidden=true;
loop();endIntro();document.getElementById('ui').style.display='none';controls.enabled=false;treasureHit=null;foundShown=true;MET.since=-100;treasure.visible=false;
try{capEl.style.display="none"}catch(e){}
window.pickLabels=function(){shown=[];pool.forEach(s=>s.visible=false)};
window.capHook=(T)=>{try{pool.forEach(s=>s.visible=false);shown=[]}catch(e){};treasure.visible=false};
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
EV.form={k:1,tg:{}};
window.SH={shot:'test',t:0};
const _ub=updateBees;updateBees=function(t,dt){post(t);_ub(t,dt)};
const HID=new THREE.Vector3(0,-300,0);
// דבורה = la grande abeille « professeure » : couronne cachée, lunettes rondes, bouche qui s'ouvre avec la voix
giant.children.forEach(c=>{if(c.isMesh&&c.material===accMat)c.visible=false});
const glasses=new THREE.Mesh(ACC.glasses,accMat);glasses.position.set(.622,.08,0);giant.add(glasses);
const mouth=new THREE.Mesh(merge([boxGeo(.03,.06,.15,0,0,0,"#D81F4B")]),accMat);mouth.position.set(.615,-.075,0);giant.add(mouth);
const amp=t=>{const AMP=(window.SHX&&window.SHX.amp)||[];const i=Math.floor(t*30);return AMP[Math.max(0,Math.min(AMP.length-1,i))]||0};
const P0=new THREE.Vector3(0,14,0),V=(x,y,z)=>new THREE.Vector3(x,y,z);
const FACE=-Math.PI/2; // tête vers la caméra (+z)
function dvora(pos,yaw,pitch,roll,s,a,gt){placeGiant(pos,yaw,s*(1+.07*a),gt);giant.rotation.set(roll,yaw,pitch);const m=Math.min(1,a);mouth.scale.set(1,.45+1.5*m,1+.25*m)}
// ---- למה נמלים הולכות בשורה? (02.12) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
const GY=11.7; // dessus du plan de travail
const bk=box(18,11,.1,new THREE.MeshBasicMaterial({color:0x1c0f06,transparent:true,opacity:.86}),1.8,12.8,-1.7);hive.add(bk);
const gnd=box(9.5,.3,2.6,M(0xD9B878),2.4,GY-.15,.2);hive.add(gnd);
const soil=box(9.5,.3,6.5,M(0x6a4526),3.0,GY-.15,.6);hive.add(soil);
const tile=box(9.5,4.5,.1,M(0x6f8aa6),2.4,13.7,-1.1);hive.add(tile);
const nest=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,.12,18),BM(0x1a0d05));nest.position.set(-.4,GY+.02,.3);hive.add(nest);
const nestR=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.0,.1,18),BM(0x8a5a2b));nestR.position.set(-.4,GY,.3);hive.add(nestR);
const crumb=new THREE.Group();crumb.add(box(.95,.6,.75,M(0xE9B866),0,.3,0));crumb.add(box(.5,.3,.5,M(0xC98F3C),.1,.7,0));hive.add(crumb);crumb.position.set(5.9,GY,.3);crumb.scale.setScalar(1.25);
const sugar=new THREE.Group();[[0,0,0],[.75,0,.1],[.35,.7,0],[-.7,0,.25]].forEach(p=>sugar.add(box(.7,.7,.7,M(0xFFFFFF),p[0],.35+p[1],p[2])));hive.add(sugar);sugar.position.set(5.9,GY,.3);
const mkAnt=(c,s)=>{const a=new THREE.Group();const m=M(c);a.add(box(.5,.28,.3,m,0,0,0));a.add(box(.24,.24,.26,m,.34,.03,0));a.add(box(.28,.26,.28,m,-.36,.02,0));a.add(box(.62,.05,.05,m,0,-.15,.17));a.add(box(.62,.05,.05,m,0,-.15,-.17));a.add(box(.05,.05,.3,m,.5,.1,0));a.scale.setScalar(s);hive.add(a);a.visible=false;return a};
const ants=[];for(let i=0;i<14;i++)ants.push(mkAnt(0xE8512C,1.2));
const army=[];for(let i=0;i<10;i++)army.push(mkAnt(0x8B1A1A,1.2));
const carry=box(.32,.2,.26,M(0xE9B866),0,.22,0);
const dotM=BM(0x39FF88);
const dots=[];for(let i=0;i<30;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.05,10),dotM);hive.add(d);d.visible=false;dots.push(d)}
const ring=[];for(let i=0;i<26;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.05,10),dotM);hive.add(d);d.visible=false;ring.push(d)}
const sweat=[];for(let i=0;i<10;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.15,8,8),new THREE.MeshBasicMaterial({color:0x7fd0ff}));hive.add(d);d.visible=false;sweat.push(d)}
const EX=new THREE.Group();EX.add(box(.22,.8,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,.5,0));EX.add(box(.22,.22,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,-.1,0));hive.add(EX);EX.visible=false;
const birds=[];for(let i=0;i<7;i++){const g=new THREE.Group();const m=M(0x4A90D9);g.add(box(.7,.3,.3,m,0,0,0));g.add(box(.28,.26,.26,M(0x1d4f8a),.45,.06,0));g.add(box(.18,.07,.1,M(0xFFB000),.66,.04,0));const w1=new THREE.Group(),w2=new THREE.Group();w1.add(box(.8,.12,.05,M(0x2f6fb8),-.4,0,0));w2.add(box(.8,.12,.05,M(0x2f6fb8),-.4,0,0));g.add(w1,w2);g.w1=w1;g.w2=w2;hive.add(g);g.visible=false;birds.push(g)}
const nodes=[bk,gnd,soil,tile,nest,nestR,crumb,sugar,EX];
function hideAll(){nodes.forEach(o=>o.visible=false);ants.concat(army).forEach(o=>o.visible=false);dots.concat(ring,sweat).forEach(o=>o.visible=false);birds.forEach(o=>o.visible=false);if(carry.parent)carry.parent.remove(carry)}
const PX=(u)=>5.7-6.0*u;                       // u=0 miette, u=1 nid
const PZ=(u)=>.3+.55*Math.sin(u*7.0);
const PP=(u)=>V(PX(u),GY+.2,PZ(u));
function putAnt(a,u,dir,t,bob){a.visible=true;const p=PP(u);a.position.set(p.x,p.y+.05*Math.sin(t*26+bob),p.z);const du=.02;const q=PP(Math.min(1,u+du)),q0=PP(Math.max(0,u-du));
  let vx=(dir>0?-1:1)*(q.x-q0.x), vz=(dir>0?-1:1)*(q.z-q0.z); // dir>0 : vers la miette
  a.rotation.set(0,-Math.atan2(vz,vx),0)}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x,y)=>dvora(V(x===undefined?-1.2:x,(y===undefined?15.7:y)+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  const base=()=>{bk.visible=true;gnd.visible=true;tile.visible=true;nest.visible=true;nestR.visible=true};
  const showDots=(n,sc)=>{for(let i=0;i<30;i++){const u=i/29;const d=dots[i];d.visible=i<n;const p=PP(u);d.position.set(p.x,GY+.04,p.z);d.scale.set(sc,1,sc)}};
  if(t<1.75){base();crumb.visible=true;DV(3.0);
    const k=t;const lx=2.2+Math.sin(k*2.2)*1.6,lz=.3+Math.cos(k*2.6)*.5;const an=ants[0];an.visible=true;an.position.set(lx,GY+.2+.05*Math.sin(k*26),lz);an.rotation.set(0,-Math.atan2(Math.cos(k*2.6)*-.5*2.6,Math.cos(k*2.2)*1.6*2.2),0);
    CAM(1.0+Math.sin(t*.9)*.5,13.2,13.6-1.2*AT(0,1.75,t),2.0,12.2,0)}
  else if(t<3.08){const k=t-1.75;base();crumb.visible=true;crumb.scale.setScalar(1.25+.12*Math.sin(k*10));DV(2.9);
    const u=1-AT(0,.9,k)*0.0;const x=2.2+AT(0,.8,k)*(5.2-2.2);const an=ants[0];an.visible=true;an.position.set(x,GY+.2+.05*Math.sin(k*26),.3);an.rotation.set(0,0,0);
    if(k>.8){EX.visible=true;EX.position.set(5.2,GY+1.4+.1*Math.sin(k*12),.4);EX.scale.setScalar(1.1)}
    CAM(2.4+Math.sin(k*1.1)*.5,13.0,12.4,3.6,12.1,0)}
  else if(t<4.84){const k=t-3.08;base();DV(2.8);
    const u=Math.min(1,AT(0,1.7,k));putAnt(ants[0],u,-1,t,0);ants[0].add(carry);carry.position.set(0,.22,0);
    const crm=new THREE.Group();showDots(Math.floor(u*30),1.2);
    CAM(2.0+Math.sin(k*1.2)*.8,13.2,12.4,2.0,12.0,0)}
  else if(t<7.93){const k=t-4.84;base();crumb.visible=true;DV(2.7);
    const g=1.0+.6*AT(0,2.5,k);showDots(30,g*(1+.1*Math.sin(t*9)));
    ants.forEach((an,i)=>{const t0=i*.33;const ph=(k-t0)/2.6;if(ph<0)return;const c=ph%1.9;
      if(c<.9)putAnt(an,Math.min(1,1-c/.9),1,t,i); else if(c<1.0)putAnt(an,0,1,t,i); else putAnt(an,Math.min(1,(c-1.0)/.9),-1,t,i)});
    CAM(1.2+Math.sin(k*.9)*.9,13.2,12.4-.3*Math.sin(k*.6),2.2,12.0,0)}
  else if(t<13.55){const k=t-7.93;soil.visible=true;bk.visible=true;DV(2.6,-1.6,15.9);
    const cx=3.3,cz=.5,R=2.35,ex=AT(11.9,13.5,t);const om=2.4*(1-.88*ex);
    if(!window._th)window._th=0;const dt=1/30;
    const th=(k<.72?k*2.4:.72*2.4+(k-.72)*2.4*(1-.5*ex));
    const flash=k<.72;
    if(flash){CAM(2.2,13.0,11.8,3.0,12.0,0);const e=ants[0];e.visible=true;e.position.set(3.0,GY+.2,.3);e.rotation.set(0,0,0);EX.visible=true;EX.position.set(3.0,GY+1.5,.3);EX.scale.setScalar(1.3);
      soil.visible=true;gnd.visible=false}
    else{
      for(let i=0;i<26;i++){const ang=i/26*6.283;const d=ring[i];d.visible=true;d.position.set(cx+R*Math.cos(ang),GY+.04,cz+R*Math.sin(ang));d.scale.set(1+.15*Math.sin(t*8+i),1,1+.15*Math.sin(t*8+i))}
      army.forEach((an,i)=>{const ang=th+i*6.283/10;an.visible=true;an.position.set(cx+R*Math.cos(ang),GY+.18+.04*Math.sin(t*26+i)-.1*ex,cz+R*Math.sin(ang));an.rotation.set(.0,-(ang+Math.PI/2),.5*ex*Math.sin(i));an.scale.set(1.2,1.2*(1-.4*ex),1.2)});
      sweat.forEach((d,i)=>{const p=((t*.9+i*.37)%1);d.visible=ex>.3;const ang=th+i*6.283/10;d.position.set(cx+R*Math.cos(ang),GY+.5+p*1.4,cz+R*Math.sin(ang));d.scale.setScalar(.8*(1-p)*ex)});
      CAM(3.3+Math.sin(k*.7)*1.2,15.6-.5*AT(2,5,k),9.6,3.3,11.8,.5)}}
  else if(t<15.24){const k=t-13.55;base();sugar.visible=true;DV(2.9,-1.4);showDots(30,1.2);
    ants.forEach((an,i)=>{const ph=(k*.75+i*.14);const c=ph%1.9;if(c<.9)putAnt(an,Math.min(1,1-c/.9),1,t,i);else if(c<1.0)putAnt(an,0,1,t,i);else putAnt(an,Math.min(1,(c-1.0)/.9),-1,t,i)});
    CAM(1.2+Math.sin(k*1.4)*.8,13.2,12.4,2.4,12.1,0)}
  else{const k=t-15.24;DV(2.7,-1.6);
    for(let i=0;i<7;i++){const arm=i===0?0:(i%2?1:-1);const n=Math.ceil(i/2);const x=0.0+k*.9+2.4-n*.95,y=13.4+arm*n*.62+.05*Math.sin(k*5+i);
      const b=birds[i];b.visible=true;b.position.set(x,y,.2);b.scale.setScalar(1.25);const f=Math.sin(k*16+i*.7)*.55;b.w1.rotation.z=-(.5+f);b.w2.rotation.z=(.5+f)}
    CAM(1.0+Math.sin(k*1.2)*.5,13.6,13.0,1.8,13.2,0)}
}
