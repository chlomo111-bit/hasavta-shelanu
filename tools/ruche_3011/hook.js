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

// ---- למה כריש עתיק יותר מעץ? (30.11) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide});
const mDk=M(0x2a1a10),mWd=M(0x8a5a2b),mLf=M(0x3FAE4B),mGray=M(0x6f8aa6),mWax=BM(0xFFC24B),mGrn=new THREE.MeshBasicMaterial({color:0x31D158}),mRed=new THREE.MeshBasicMaterial({color:0xFF3B30});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
function mkShark(c){const mm=M(c||0x3f6a96);const shark=new THREE.Group();shark.add(box(3.4,.9,1.0,mm,0,0,0));const n=new THREE.Mesh(new THREE.ConeGeometry(.5,1.2,4),mm);n.rotation.z=-Math.PI/2;n.position.x=2.2;shark.add(n);const f=new THREE.Mesh(new THREE.ConeGeometry(.42,1.1,3),mm);f.position.set(0,.95,0);shark.add(f);const t=new THREE.Mesh(new THREE.ConeGeometry(.5,1.2,3),mm);t.rotation.z=Math.PI/2;t.position.x=-2.2;shark.add(t);shark.add(box(.5,.12,.2,M(0xe8f0f7),1.6,-.3,.52));shark.add(box(.18,.18,.12,new THREE.MeshBasicMaterial({color:0xffffff}),1.5,.2,.52));shark.add(box(.08,.08,.14,new THREE.MeshBasicMaterial({color:0x000000}),1.53,.2,.55));return shark}
function mkTree(){const tree=new THREE.Group();tree.add(box(.7,2.2,.7,mWd,0,1.1,0));tree.add(box(2.4,1.2,2.4,mLf,0,2.7,0));tree.add(box(1.6,1.0,1.6,M(0x2d8a3a),0,3.6,0));return tree}
const waterM=new THREE.MeshBasicMaterial({color:0x1b6ca8,transparent:true,opacity:.55,side:THREE.DoubleSide});
const water=box(7.5,4.6,.1,waterM,0,0,-1.2);hive.add(water);water.visible=false;
const bubs=[];for(let i=0;i<14;i++){const b=box(.14,.14,.14,new THREE.MeshBasicMaterial({color:0xBFE9FF}),0,0,0);hive.add(b);b.visible=false;bubs.push(b)}
const gnd=box(7.0,.35,2.2,M(0x4a7a3a),0,0,0);hive.add(gnd);gnd.visible=false;
const sA=mkShark(),sB=mkShark(),sC=mkShark(0x7fa6c8),tA=mkTree(),tB=mkTree();[sA,sB,sC,tA,tB].forEach(o=>{hive.add(o);o.visible=false});
// frise : ancien requin / arbre / requin moderne
const tl=new THREE.Group();hive.add(tl);tl.visible=false;
tl.add(box(5.2,.14,.1,mWd,0,0,0));[-2.5,2.5].forEach(x=>tl.add(box(.14,.5,.1,mWax,x,0,0)));
const tlS=mkShark(0x3f6a96),tlT=mkTree(),tlN=mkShark(0x6fb0e0),tlNow=box(.2,.8,.12,mRed,2.5,0,0);
tl.add(tlS,tlT,tlN,tlNow);
const mQ=new THREE.Group();{mQ.add(box(.28,.28,.1,mWax,0,-.55,0));mQ.add(box(.28,.7,.1,mWax,0,0,0).clone());const t=box(.7,.26,.1,mWax,0,.55,0);mQ.add(t);const t2=box(.26,.4,.1,mWax,.22,.3,0);mQ.add(t2)}hive.add(mQ);mQ.visible=false;
const halo=new THREE.Mesh(new THREE.CircleGeometry(2.2,28),new THREE.MeshBasicMaterial({color:0xFFC24B,transparent:true,opacity:.55}));hive.add(halo);halo.visible=false;
const honey=new THREE.Group();{const c=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,.5,6),M(0xFFB020));c.rotation.x=Math.PI/2;honey.add(c);const d=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,.52,6),new THREE.MeshBasicMaterial({color:0xFFE07A}));d.rotation.x=Math.PI/2;d.position.z=.03;honey.add(d)}
hive.add(honey);honey.visible=false;
const ALL=[water,gnd,sA,sB,sC,tA,tB,tl,mQ,halo,honey];
function hideAll(){ALL.forEach(o=>o.visible=false);bubs.forEach(b=>b.visible=false)}
function bubbles(cx,cy,t){bubs.forEach((b,i)=>{b.visible=true;const p=((t*.6+i*.173)%1);b.position.set(cx+((i*37)%13-6)*.35,cy-1.9+p*3.8,.3+(i%3)*.2);b.scale.setScalar(.6+.5*((i*7)%5)/5)})}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x)=>dvora(V(x===undefined?-1.2:x,15.7+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  if(t<2.2){const k=t;DV(3.0);water.visible=true;water.position.set(1.4,12.6,-1.2);bubbles(1.4,12.6,t);
    sA.visible=true;sA.position.set(.9+Math.sin(k*2)*.2,12.6+Math.sin(k*4)*.1,0);sA.rotation.y=.25;sA.scale.setScalar(.5);
    gnd.visible=true;gnd.position.set(1.4,10.9,0);tA.visible=true;tA.position.set(3.2,11.1,.2);tA.rotation.y=Math.sin(k*2)*.3;tA.scale.setScalar(.5);
    CAM(Math.sin(t*.8)*.6,14.0,14.4-1.6*AT(0,2.2,t),.8,13.0,0)}
  else if(t<6.4){const k=t-2.2;DV(2.8);water.visible=true;water.position.set(1.4,12.6,-1.2);bubbles(1.4,12.6,t);
    sA.visible=true;sA.position.set(1.4+Math.sin(k*1.3)*1.0,12.6+Math.sin(k*3.5)*.15,0);sA.rotation.y=Math.cos(k*1.3)>0?.35:Math.PI-.35;sA.scale.setScalar(.65);
    CAM(1.3+Math.sin(k*.9)*.8,13.8,12.8-.5*Math.sin(k*.6),1.4,12.8,0)}
  else if(t<9.1){const k=t-6.4;DV(2.7);water.visible=true;water.position.set(.4,12.6,-1.2);water.scale.set(.6,1,1);bubbles(.4,12.6,t);
    sA.visible=true;sA.position.set(.3+Math.sin(k*1.6)*.3,12.7+Math.sin(k*3.5)*.1,0);sA.rotation.y=.3;sA.scale.setScalar(.5);
    gnd.visible=true;gnd.position.set(3.0,10.9,0);gnd.scale.set(.5,1,1);tA.visible=true;tA.position.set(3.0,11.1,.2);tA.scale.setScalar(.01+.55*AT(.9,2.3,k));tA.rotation.y=Math.sin(k*2)*.2;
    CAM(1.6+Math.sin(k*.8)*.7,13.9,12.6,1.6,12.7,0)}
  else if(t<10.3){const k=t-9.1;DV(3.0);mQ.visible=true;mQ.position.set(3.4,14.5+Math.sin(k*5)*.15,.5);mQ.scale.setScalar(1.4);
    sA.visible=true;sA.position.set(1.0,12.4+Math.abs(Math.sin(k*6))*.3,0);sA.rotation.y=.3;sA.scale.setScalar(.5);
    tA.visible=true;tA.position.set(3.3,11.5,.2);tA.scale.setScalar(.45);gnd.visible=true;gnd.position.set(2.2,11.35,0);gnd.scale.set(.6,1,1);
    CAM(Math.sin(k*3)*.4,14.0,12.6-.8*k,1.2,12.9,0)}
  else if(t<15.9){const k=t-10.3;DV(2.5,-1.5);tl.visible=true;tl.position.set(1.6,12.2,0);tl.scale.setScalar(1.0);
    tlS.position.set(-2.0,.9,0);tlS.scale.setScalar(.36);tlT.position.set(-1.0,.25,0);tlT.scale.setScalar(.3);tlN.position.set(.9,.9,0);tlN.scale.setScalar(.36);
    tlS.visible=true;tlT.visible=k>1.2;tlN.visible=k>3.2;tlNow.scale.y=1+.2*Math.sin(k*6);
    tlS.rotation.y=Math.sin(k*2)*.3;tlN.rotation.y=Math.sin(k*2)*.3;tlT.rotation.y=Math.sin(k*2)*.3;
    if(k>3.2)tlN.position.y=.9+.15*Math.sin(k*8);
    CAM(1.4+Math.sin(k*.7)*.7,13.8,11.2-.4*AT(0,5,k),1.4,12.5,0)}
  else if(t<17.8){const k=t-15.9;DV(2.4,-1.5);halo.visible=true;halo.position.set(1.6,12.6,-.6);halo.scale.setScalar(1+.08*Math.sin(k*7));
    sA.visible=true;sA.position.set(1.6,12.6+Math.sin(k*4)*.12,0);sA.rotation.y=.4+Math.sin(k*2)*.2;sA.scale.setScalar(.75+.05*Math.sin(k*6));
    CAM(1.4+Math.sin(k*1.1)*.6,13.7,12.0,1.5,12.7,0)}
  else if(t<19.4){const k=t-17.8;DV(2.9,-1.2);water.visible=true;water.position.set(1.6,12.6,-1.2);bubbles(1.6,12.6,t);
    sA.visible=true;sA.position.set(1.6+Math.sin(k*3)*.4,12.6+Math.sin(k*5)*.15,0);sA.rotation.y=Math.cos(k*3)>0?.35:Math.PI-.35;sA.scale.setScalar(.6);
    CAM(1.0+Math.sin(k*1.2)*.6,13.9,12.2,1.2,13.0,0)}
  else{const k=t-19.4;DV(2.7,-1.2);honey.visible=true;honey.position.set(1.7,12.6+Math.sin(k*4)*.2,0);honey.rotation.z=k*.5;honey.scale.setScalar(1.1+.08*Math.sin(k*6));
    CAM(1.0+Math.sin(k*1.2)*.6,13.9,12.0,1.0,13.0,0)}
}
