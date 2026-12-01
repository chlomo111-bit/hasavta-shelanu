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
// ---- למה דבש לא מתקלקל? (01.12) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide});
const mWax=BM(0xFFC24B),mRed=new THREE.MeshBasicMaterial({color:0xFF3B30}),mGrn=new THREE.MeshBasicMaterial({color:0x31D158});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
function mkJar(){const j=new THREE.Group();
 const gl=new THREE.Mesh(new THREE.CylinderGeometry(1.15,1.15,2.5,18),new THREE.MeshBasicMaterial({color:0xCFEFFF,transparent:true,opacity:.4,side:THREE.DoubleSide}));j.add(gl);
 const hn=new THREE.Mesh(new THREE.CylinderGeometry(1.05,1.05,1.9,18),new THREE.MeshBasicMaterial({color:0xE58A00}));hn.position.y=-.25;j.add(hn);
 const hs=new THREE.Mesh(new THREE.CylinderGeometry(1.05,1.05,.06,18),new THREE.MeshBasicMaterial({color:0xFFB62E}));hs.position.y=.7;j.add(hs);
 const lid=new THREE.Mesh(new THREE.CylinderGeometry(1.2,1.2,.4,18),new THREE.MeshBasicMaterial({color:0x7a4a0a}));lid.position.y=1.45;j.add(lid);j.lid=lid;
 const lab=box(1.3,.9,.05,new THREE.MeshBasicMaterial({color:0xFFF3C4}),0,-.3,1.12);j.add(lab);
 const hx=new THREE.Mesh(new THREE.CylinderGeometry(.3,.3,.07,6),new THREE.MeshBasicMaterial({color:0xE08A00}));hx.rotation.x=Math.PI/2;hx.position.set(0,-.3,1.17);j.add(hx);
 return j}
const bk=box(18,11,.1,new THREE.MeshBasicMaterial({color:0x1c0f06,transparent:true,opacity:.86}),1.8,12.8,-1.7);hive.add(bk);
const jar=mkJar();hive.add(jar);jar.visible=false;
const jar2=mkJar();hive.add(jar2);jar2.visible=false;
const pyr=[0,1].map(()=>{const p=new THREE.Mesh(new THREE.ConeGeometry(1.5,2.0,4),M(0xE0B060));p.rotation.y=Math.PI/4;hive.add(p);p.visible=false;return p});
const gnd=box(7.5,.3,2.4,M(0xD9B878),0,0,0);hive.add(gnd);gnd.visible=false;
const shelf=box(6.5,.3,1.6,M(0x8a5a2b),0,0,0);hive.add(shelf);shelf.visible=false;
const tile=box(7.5,5,.1,M(0x6f8aa6),0,0,-1.1);hive.add(tile);tile.visible=false;
const drops=[];for(let i=0;i<12;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.17,8,8),new THREE.MeshBasicMaterial({color:0x7fd0ff}));hive.add(d);d.visible=false;drops.push(d)}
const bub=[];for(let i=0;i<14;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.15,8,8),new THREE.MeshBasicMaterial({color:i%2?0xffffff:0x6BE07A}));hive.add(d);d.visible=false;bub.push(d)}
const X=new THREE.Group();const x1=box(1.8,.28,.1,mRed,0,0,0);x1.rotation.z=.78;const x2=box(1.8,.28,.1,mRed,0,0,0);x2.rotation.z=-.78;X.add(x1,x2);hive.add(X);X.visible=false;
const ck=new THREE.Group();{const a=box(.35,1.0,.1,mGrn,-.35,-.1,0);a.rotation.z=.8;const b=box(.35,1.9,.1,mGrn,.3,.15,0);b.rotation.z=-.7;ck.add(a,b)}hive.add(ck);ck.visible=false;
const lemon=new THREE.Group();{const l=new THREE.Mesh(new THREE.SphereGeometry(.9,14,12),M(0xFFE23A));l.scale.set(1.3,1,1);lemon.add(l);lemon.add(box(.5,.12,.1,M(0x3FAE4B),.1,.95,0))}hive.add(lemon);lemon.visible=false;
function mkBee(){const b=new THREE.Group();b.add(box(.9,.6,.6,new THREE.MeshBasicMaterial({color:0xFFD21A}),0,0,0));[-.2,.15].forEach(x=>b.add(box(.14,.62,.62,M(0x1a1008),x,0,0)));b.add(box(.3,.35,.5,M(0x1a1008),.55,.05,0));const w=box(.6,.05,.5,new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.8}),-.05,.4,0);b.add(w);b.w=w;return b}
const bee=mkBee();hive.add(bee);bee.visible=false;
const ants=[];for(let i=0;i<9;i++){const a=new THREE.Group();a.add(box(.5,.28,.3,M(0xE8512C),0,0,0));a.add(box(.22,.22,.24,M(0xE8512C),.34,.03,0));a.add(box(.5,.05,.05,M(0xE8512C),0,-.15,.16));a.add(box(.5,.05,.05,M(0xE8512C),0,-.15,-.16));hive.add(a);a.visible=false;ants.push(a)}
const ALL=[jar,jar2,pyr[0],pyr[1],gnd,shelf,tile,X,ck,lemon,bee];
function hideAll(){ALL.forEach(o=>o.visible=false);drops.forEach(o=>o.visible=false);bub.forEach(o=>o.visible=false);ants.forEach(o=>o.visible=false)}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x)=>dvora(V(x===undefined?-1.2:x,15.7+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  const JAR=(o,x,y,s,ry)=>{o.visible=true;o.position.set(x,y,0);o.scale.setScalar(s);o.rotation.y=ry||0};
  if(t<1.4){const k=t;DV(3.0);JAR(jar,1.9,12.6+Math.sin(k*5)*.1,1.0,Math.sin(k*2)*.35);jar.lid.position.y=1.45;
    CAM(Math.sin(t*.9)*.6,14.0,14.4-1.6*AT(0,1.4,t),1.0,13.0,0)}
  else if(t<4.0){const k=t-1.4;DV(2.8);JAR(jar,1.5,12.5,1.0,Math.sin(k*1.5)*.4);jar.lid.position.y=1.45;
    gnd.visible=true;gnd.position.set(3.6,11.2,0);pyr.forEach((p,i)=>{p.visible=true;p.position.set(3.2+i*1.9,12.2-.0,-.5);p.scale.setScalar(.45+.1*i+.04*Math.sin(k*5))});
    CAM(1.2+Math.sin(k*.9)*.8,13.8,12.8-.5*Math.sin(k*.6),2.0,12.8,0)}
  else if(t<6.1){const k=t-4.0;DV(2.7);JAR(jar,0.6,12.6,1.0,.25);
    drops.forEach((d,i)=>{const p=((k*.7+i*.19)%1);d.visible=i<8;d.position.set(1.4+p*3.0+((i*3)%5)*.05,13.0+Math.sin(p*6.28+i)*.5-p*.6,.5);d.scale.setScalar(1-p*.7)});
    X.visible=true;X.position.set(3.4,12.9,.8);X.scale.setScalar(.8+.1*Math.sin(k*8));
    CAM(1.6+Math.sin(k*.9)*.7,13.8,12.6,1.8,12.8,0)}
  else if(t<7.7){const k=t-6.1;DV(2.7);JAR(jar,1.0,12.4,.95,.2);lemon.visible=true;lemon.position.set(3.4,13.3+Math.sin(k*6)*.15,.4);lemon.rotation.z=Math.sin(k*5)*.2;lemon.scale.setScalar(.8+.08*Math.sin(k*8));
    CAM(1.8+Math.sin(k*1.1)*.6,13.7,12.4,2.0,12.9,0)}
  else if(t<12.0){const k=t-7.7;DV(2.5,-1.6);JAR(jar,2.3,12.3,1.0,.3+Math.sin(k*1.5)*.2);
    const bx=-.2+AT(0,1.6,k)*1.8+Math.sin(k*3)*.15;bee.visible=true;bee.position.set(bx,13.6+Math.sin(k*5)*.25,.8);bee.rotation.y=0;bee.w.rotation.z=Math.sin(k*40)*.5;bee.scale.setScalar(.9);
    bub.forEach((d,i)=>{const p=((k*.5+i*.131)%1);d.visible=k>1.6;d.position.set(2.3+((i*37)%13-6)*.13,11.6+p*2.0,.6+(i%3)*.15);d.scale.setScalar(.7+.5*((i*7)%5)/5)});
    CAM(1.4+Math.sin(k*.8)*.8,13.6,11.6-.4*AT(0,4,k),1.8,12.5,0)}
  else if(t<13.4){const k=t-12.0;DV(2.9,-1.4);JAR(jar,2.0,12.4,1.0,.2);jar.lid.position.y=1.45+3.5*(1-AT(0,.7,k));
    ck.visible=k>.8;ck.position.set(4.0,13.6,.8);ck.scale.setScalar(.9);
    CAM(1.2+Math.sin(k*1.5)*.6,13.8,12.4,1.8,12.9,0)}
  else if(t<15.4){const k=t-13.4;DV(3.0,-1.2);tile.visible=true;tile.position.set(2.6,13.0,-1.4);shelf.visible=true;shelf.position.set(2.6,11.0,-.2);
    JAR(jar,2.0,12.45,.95,Math.sin(k*3)*.3);JAR(jar2,3.6,12.45,.8,-.25);
    CAM(1.0+Math.sin(k*1.2)*.6,13.7,12.4,2.0,12.8,0)}
  else{const k=t-15.4;DV(2.7,-1.2);gnd.visible=true;gnd.position.set(2.4,11.55,0);gnd.scale.set(1,1,1);
    ants.forEach((a,i)=>{a.visible=true;a.scale.setScalar(1.3);a.visible=i<6;const x=-1.5+((k*1.4+i*1.4)%8.4);a.position.set(x,11.95+.06*Math.sin(k*12+i),.4);});
    CAM(1.0+Math.sin(k*1.2)*.6,13.4,11.6,2.2,12.2,0)}
}
