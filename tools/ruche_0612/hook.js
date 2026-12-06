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
// ---- איך להקות זרזירים לא מתנגשות? (06.12) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c,o)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,transparent:o!==undefined,opacity:o===undefined?1:o});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
const sky=box(60,40,.1,BM(0xF2905C),2,13,-3.2);hive.add(sky);

const clouds=[];[[-6,16,-2.6,3.2],[2,10.5,-2.8,4],[9,16,-2.5,2.6],[14,11,-2.9,3.6],[-12,11.5,-2.7,3],[20,16.5,-2.6,3]].forEach(c=>{const g=new THREE.Group();g.add(box(c[3],.8,.2,BM(0xFFE1C4,.8),0,0,0));g.add(box(c[3]*.6,.7,.2,BM(0xFFE1C4,.8),c[3]*.1,.6,0));g.position.set(c[0],c[1],c[2]);g.bx=c[0];hive.add(g);clouds.push(g)});
const bodyM=M(0x1b2540),headM=M(0x0e1526),beakM=M(0xFFB000),wingM=M(0x2c3a63),goldM=M(0xFFC24B);
const mkBird=(gold)=>{const g=new THREE.Group();g.add(box(.8,.34,.34,gold?goldM:bodyM,0,0,0));g.add(box(.3,.28,.28,gold?goldM:headM,.5,.07,0));g.add(box(.2,.08,.1,beakM,.72,.04,0));g.add(box(.3,.12,.12,wingM,-.55,.02,0));
  const w1=new THREE.Group(),w2=new THREE.Group();w1.add(box(.46,.08,.8,gold?goldM:wingM,-.05,0,.4));w2.add(box(.46,.08,.8,gold?goldM:wingM,-.05,0,-.4));g.add(w1,w2);g.w1=w1;g.w2=w2;g.rotation.order='YZX';hive.add(g);g.visible=false;return g};
const N=44;const fl=[];for(let i=0;i<N;i++){const b=mkBird(i===0);b.ph=[Math.random()*6.28,Math.random()*6.28,Math.random()*6.28];b.fr=[.5+Math.random()*.9,.6+Math.random()*.9,.4+Math.random()*.8];b.w=Math.random()*6.28;fl.push(b)}
const flap=(b,ph,amp)=>{const f=Math.sin(ph)*amp;b.w1.rotation.x=f;b.w2.rotation.x=-f};
const lmat=BM(0xFFC24B,.95);const lines=[];for(let i=0;i<7;i++){const l=box(.16,.16,1,lmat,0,0,0);hive.add(l);l.visible=false;lines.push(l)}
const crown=new THREE.Group();crown.add(box(.7,.24,.3,goldM,0,0,0));[-.25,0,.25].forEach(x=>crown.add(box(.14,.32,.28,goldM,x,.26,0)));hive.add(crown);crown.visible=false;
const redM=new THREE.MeshBasicMaterial({color:0xE0243C});const xx=new THREE.Group();[.785,-.785].forEach(r=>{const s=box(1.5,.2,.1,redM,0,0,.3);s.rotation.z=r;xx.add(s)});hive.add(xx);xx.visible=false;
const wire=box(40,.1,.1,M(0x222222),3,13.0,0);hive.add(wire);wire.visible=false;
const EX=new THREE.Group();EX.add(box(.26,.9,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,.5,0));EX.add(box(.26,.26,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,-.1,0));hive.add(EX);EX.visible=false;
const C0=V(2.7,13.7,0);
const pfl=(b,t,k,sh)=>{const s=t*.9,q=b.ph,f=b.fr,i=fl.indexOf(b);return V(C0.x+k*3.1*Math.sin(f[0]*s+q[0])*Math.cos(s*.5+i*.01),C0.y+k*1.6*Math.sin(f[1]*s+q[1]),k*2.2*Math.sin(f[2]*s+q[2]))};
function hideAll(){fl.forEach(o=>o.visible=false);lines.forEach(o=>o.visible=false);crown.visible=false;xx.visible=false;wire.visible=false;EX.visible=false}
function placeFlock(t,k,gs){fl.forEach((b,i)=>{const p=pfl(b,t,k),p2=pfl(b,t-.06,k);b.visible=true;b.position.copy(p);const dx=p.x-p2.x,dy=p.y-p2.y,dz=p.z-p2.z;b.rotation.set(0,Math.atan2(-dz,dx),Math.atan2(dy,Math.hypot(dx,dz)));b.scale.setScalar(i===0?gs*1.15:gs*.55);flap(b,t*13+b.w,.7)})}
function link(on,cnt,fi,pool){const f=fl[fi];const arr=pool.filter(b=>b!==f&&b.visible).map(b=>[b.position.distanceTo(f.position),b]).sort((a,b)=>a[0]-b[0]).slice(0,7);
  lines.forEach((l,i)=>{if(!on||i>=cnt||!arr[i]){l.visible=false;return}const q=arr[i][1].position;l.visible=true;l.position.copy(f.position).lerp(q,.5);l.scale.set(1,1,arr[i][0]);l.lookAt(q)})}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x,y)=>dvora(V(x===undefined?-1.0:x,(y===undefined?15.2:y)+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  clouds.forEach((c,i)=>{c.position.x=c.bx-t*(1.0+.3*(i%3))});
  if(t<3.0){DV(2.3,.5,15.6);placeFlock(t,1.0,1.0);
    CAM(1.4+Math.sin(t*.9)*.6,13.7,13.0-.9*AT(0,3,t),2.4,13.6,0)}
  else if(t<4.7){const k=t-3.0;DV(2.0,.6,15.9);placeFlock(t,1.0,1.0);
    crown.visible=true;crown.position.set(2.6,16.0+.1*Math.sin(t*8),0.2);crown.scale.setScalar(1.5);
    if(k>.55){xx.visible=true;xx.position.set(2.6,16.1,.4);xx.scale.setScalar(1.9*Math.min(1,(k-.55)*5))}
    CAM(1.6+Math.sin(k*1.0)*.5,13.8,12.3,2.4,14.0,0)}
  else if(t<7.0){const k=t-4.7;DV(1.9,.7,16.0);placeFlock(t,1.0,1.0);
    link(true,Math.min(7,Math.floor((t-4.95)/.17)+1),0,fl);
    CAM(2.0+Math.sin(k*.9)*.6,13.7,11.8-1.3*AT(0,2.3,k),fl[0].position.x*.5+.9,fl[0].position.y,0)}
  else if(t<8.2){const k=t-7.0;DV(1.9,.7,16.0);placeFlock(t,1.0,1.0);link(true,7,0,fl);
    EX.visible=true;EX.position.set(2.2,16.6+.12*Math.sin(k*12),.4);EX.scale.setScalar(1.5);
    CAM(2.0+Math.sin(k*1.0)*.5,13.8,11.0,fl[0].position.x*.5+.9,fl[0].position.y,0)}
  else if(t<9.2){const k=t-8.2;DV(1.9,.7,16.0);const kk=1-.5*AT(0,.6,k);placeFlock(t,kk,1.0);link(true,7,0,fl);
    CAM(2.4+Math.sin(k*1.0)*.4,13.8,10.4,fl[0].position.x*.5+.9,fl[0].position.y,0)}
  else if(t<10.3){const k=t-9.2;DV(1.9,.7,16.0);const kk=.5+1.5*AT(0,.7,k);placeFlock(t,kk,1.0);link(true,7,0,fl);
    CAM(2.0+Math.sin(k*1.0)*.4,13.8,12.8,fl[0].position.x*.5+.9,fl[0].position.y,0)}
  else if(t<11.3){const k=t-10.3;DV(2.0,.7,16.0);const kk=2.0-.9*AT(0,.7,k);placeFlock(t,kk,1.0);link(true,7,0,fl);
    CAM(2.4+Math.sin(k*1.0)*.5,13.8,12.0,fl[0].position.x*.5+.9,fl[0].position.y,0)}
  else if(t<13.8){const k=t-11.3;DV(2.1,.8,16.0);
    // 7 amis autour de l'oiseau doré
    fl.forEach((b,i)=>{if(i>7){b.visible=false;return}b.visible=true;const ang=k*1.0+i*(6.283/7);
      if(i===0){b.position.set(2.5,13.7+.1*Math.sin(t*7),0);b.scale.setScalar(1.3);b.rotation.set(0,0,0)}
      else{b.position.set(2.5+2.5*Math.cos(ang-6.283/7),13.7+1.9*Math.sin(ang-6.283/7),Math.sin(ang)*.8);b.scale.setScalar(.8);b.rotation.set(0,0,0)}
      flap(b,t*12+i,.6)});
    link(true,Math.min(7,Math.floor(k/.12)+1),0,fl);
    CAM(2.2+Math.sin(k*.9)*.4,13.7,12.6-1.2*AT(0,2.5,k),2.6,13.7,0)}
  else{const k=t-13.8;DV(2.1,.8,16.0);
    wire.visible=true;wire.position.y=13.0;const b=fl[0];b.visible=true;b.position.set(1.9,13.22,0);b.scale.setScalar(1.2);b.rotation.set(0,0,0);b.w1.rotation.x=.1;b.w2.rotation.x=-.1;
    const b2=fl[1];b2.visible=true;b2.position.set(3.7,13.2,0);b2.scale.setScalar(1.0);b2.rotation.set(0,Math.PI,0);flap(b2,0,0);
    EX.visible=k>1.2;EX.position.set(1.9,15.0+.1*Math.sin(t*10),.4);EX.scale.setScalar(1.4);
    CAM(2.0+Math.sin(k*.9)*.5,13.6,11.6-.9*AT(0,2.5,k),2.6,13.5,0)}
}
