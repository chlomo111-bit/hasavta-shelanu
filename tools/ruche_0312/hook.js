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
// ---- למה ציפורים עפות בצורת V? (03.12) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c,o)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,transparent:o!==undefined,opacity:o===undefined?1:o});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
const sky=box(60,40,.1,BM(0x4FA9EE),2,13,-3.2);hive.add(sky);
const clouds=[];[[-6,16,-2.6,3.2],[2,10.5,-2.8,4],[9,15,-2.5,2.6],[14,11,-2.9,3.6],[-12,11.5,-2.7,3],[20,16.5,-2.6,3],[26,10.8,-2.8,3.4]].forEach(c=>{const g=new THREE.Group();g.add(box(c[3],.9,.2,BM(0xFFFFFF),0,0,0));g.add(box(c[3]*.6,.8,.2,BM(0xFFFFFF),c[3]*.1,.7,0));g.position.set(c[0],c[1],c[2]);g.bx=c[0];hive.add(g);clouds.push(g)});
const bodyM=M(0x24324f),headM=M(0x101a2e),beakM=M(0xFFB000),wingM=M(0x3a4f7a);
const mkBird=(col)=>{const g=new THREE.Group();g.add(box(.8,.34,.34,col?M(col):bodyM,0,0,0));g.add(box(.3,.28,.28,headM,.5,.07,0));g.add(box(.2,.08,.1,beakM,.72,.04,0));g.add(box(.3,.12,.12,wingM,-.55,.02,0));
  const w1=new THREE.Group(),w2=new THREE.Group();w1.add(box(.46,.08,.8,wingM,-.05,0,.4));w2.add(box(.46,.08,.8,wingM,-.05,0,-.4));g.add(w1,w2);g.w1=w1;g.w2=w2;hive.add(g);g.visible=false;return g};
const birds=[];for(let i=0;i<7;i++)birds.push(mkBird());
const flap=(b,ph,amp)=>{const f=Math.sin(ph)*amp;b.w1.rotation.x=f;b.w2.rotation.x=-f};
const slot=(i,bx,by)=>{if(i===0)return V(bx,by,0);const arm=i%2?1:-1,n=Math.ceil(i/2);return V(bx-n*1.0,by+arm*n*.66,0)};
const ymat=BM(0xFFC24B,.9),wmat=BM(0xFFFFFF,.85),bluem=BM(0x2f8fff,.9),dotM=BM(0x39FF88);
const arrows=[];for(let i=0;i<8;i++){const g=new THREE.Group();g.add(box(.16,.8,.1,ymat,0,0,0));const l=box(.5,.14,.1,ymat,-.17,.38,0);l.rotation.z=.7;const r=box(.5,.14,.1,ymat,.17,.38,0);r.rotation.z=-.7;g.add(l,r);hive.add(g);g.visible=false;arrows.push(g)}
const waves=[];for(let i=0;i<16;i++){const b=box(.8,.35,.5,bluem,0,0,0);hive.add(b);b.visible=false;waves.push(b)}
const dots=[];for(let i=0;i<34;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(.14,.14,.06,10),dotM);d.rotation.x=Math.PI/2;hive.add(d);d.visible=false;dots.push(d)}
const sweat=[];for(let i=0;i<8;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.14,8,8),new THREE.MeshBasicMaterial({color:0x2f9bff}));hive.add(d);d.visible=false;sweat.push(d)}
const EX=new THREE.Group();EX.add(box(.26,.9,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,.5,0));EX.add(box(.26,.26,.1,new THREE.MeshBasicMaterial({color:0xFFC24B}),0,-.1,0));hive.add(EX);EX.visible=false;
const crown=new THREE.Group();crown.add(box(.5,.18,.3,M(0xFFC24B),0,0,0));[-.18,0,.18].forEach(x=>crown.add(box(.1,.24,.28,M(0xFFC24B),x,.2,0)));hive.add(crown);crown.visible=false;
const star=[];const SM=M(0x1a1a2e);for(let i=0;i<80;i++){const b=box(.28,.12,.12,SM,0,0,0);b.rotation.order='YXZ';hive.add(b);b.visible=false;b.ph=[Math.random()*6.28,Math.random()*6.28,Math.random()*6.28];b.fr=[.5+Math.random()*.9,.6+Math.random()*.9,.4+Math.random()*.8];star.push(b)}
function hideAll(){birds.forEach(o=>o.visible=false);arrows.concat(waves,dots,sweat,star).forEach(o=>o.visible=false);EX.visible=false;crown.visible=false}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x,y)=>dvora(V(x===undefined?-1.0:x,(y===undefined?15.2:y)+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  clouds.forEach((c,i)=>{c.position.x=c.bx-t*(1.2+.3*(i%3))});
  const place=(i,p,sc,ph,am)=>{const b=birds[i];b.visible=true;b.position.copy(p);b.scale.setScalar(sc);flap(b,ph,am)};
  const bx=3.4+Math.sin(t*1.1)*.4,by=13.6+Math.sin(t*1.7)*.25;
  if(t<1.76){DV(3.0);
    for(let i=0;i<7;i++){const p=slot(i,bx+.3,by-.3);p.y+=.07*Math.sin(t*5+i);place(i,p,1.2,t*14+i*.6,.7)}
    CAM(1.2+Math.sin(t*.9)*.5,13.4,13.4-.8*AT(0,1.76,t),2.0,13.4,0)}
  else if(t<4.64){const k=t-1.76;DV(1.9,.2,16.1);
    const L=V(3.8,13.2+.1*Math.sin(t*6),0),F=V(2.5,14.0+.12*Math.sin(t*6+1),0);
    place(0,L,1.6,t*13,.8);place(1,F,1.6,t*13,.35);
    arrows.forEach((g,i)=>{const p=((k*.55+i*.14)%1);g.visible=k>.5;g.position.set(1.6+(i%4)*.55-.2*p,12.6+p*2.6+(i%2)*.3,.3+(i%3)*.2);g.scale.setScalar(.8*(1-.3*p))});
    CAM(2.9+Math.sin(k*1.0)*.6,13.6,9.6-.8*AT(0,2.8,k),2.6,13.5,0)}
  else if(t<7.2){const k=t-4.64;DV(1.9,.2,16.1);
    const wv=(x,tt)=>12.2+.55*Math.sin(x*.9-tt*3.2);
    waves.forEach((b,i)=>{const x=-1+i*.62;b.visible=true;b.position.set(x,wv(x,k),.4);b.rotation.z=Math.cos(x*.9-k*3.2)*.45});
    const fx=2.6;const F=V(fx,wv(fx,k)+1.1,0);const L=V(4.2,13.8,0);
    place(0,L,1.5,t*13,.8);place(1,F,1.5,t*10,.2);
    CAM(2.4+Math.sin(k*1.0)*.7,13.0,10.4,2.4,12.9,0)}
  else if(t<10.8){const k=t-7.2;DV(1.9,.2,16.1);
    const pa=(x,tt)=>13.4+.5*Math.sin((x-3.9)*1.5+tt*0);const lead=(tt)=>13.4+.5*Math.sin(tt*6.2);
    // piste verte : le sillage du meneur ; la suiveuse repasse exactement dessus
    const LX=4.4,FX=2.5;const Lp=V(LX,lead(k),0);
    dots.forEach((d,i)=>{const u=i/33;const x=LX-u*5.2;const tt=k+u*5.2/ (3.0);d.visible=u>0.03;d.position.set(x,lead(k-(LX-x)/3.0),.1);d.scale.setScalar(1+.15*Math.sin(t*9+i))});
    const Fp=V(FX,lead(k-(LX-FX)/3.0)+.0,0);
    place(0,Lp,1.4,k*6.2,.0);birds[0].w1.rotation.x=Math.sin(k*6.2*1.0)*.75;birds[0].w2.rotation.x=-Math.sin(k*6.2)*.75;
    place(1,Fp,1.4,0,0);const fph=(k-(LX-FX)/3.0)*6.2;birds[1].w1.rotation.x=Math.sin(fph)*.75;birds[1].w2.rotation.x=-Math.sin(fph)*.75;
    if(k<1.0){EX.visible=true;EX.position.set(3.2,15.9+.12*Math.sin(k*12),.4);EX.scale.setScalar(1.3)}
    CAM(2.6+Math.sin(k*.8)*.8,13.6,10.8-.6*AT(0,3.6,k),2.8,13.5,0)}
  else if(t<12.85){const k=t-10.8;DV(2.1,-.2,16.3);
    const sw=AT(.7,1.5,k);const P=(i)=>{const j=i===0?1:(i===1?0:i);return slot(j,bx,by)};
    // meneur (0) en sueur : recule ; le n°1 prend la tête
    const p0=slot(0,bx,by).lerp(slot(1,bx,by),sw),p1=slot(1,bx,by).lerp(slot(0,bx,by),sw);
    place(0,p0,1.25,t*10,.55);place(1,p1,1.25,t*14,.7);
    for(let i=2;i<7;i++)place(i,slot(i,bx,by),1.25,t*14+i*.6,.7);
    sweat.forEach((d,i)=>{const p=((t*.9+i*.31)%1);d.visible=k<1.2;d.position.set(p0.x-.1+(i%3)*.2,p0.y+.4+p*.9,.4);d.scale.setScalar(.9*(1-p))});
    if(sw>.95){crown.visible=true;crown.position.set(p1.x+.1,p1.y+.65,0);crown.scale.setScalar(1.3)}
    CAM(1.6+Math.sin(k*1.0)*.5,13.4,12.6,2.4,13.4,0)}
  else if(t<14.2){const k=t-12.85;DV(2.1,-.2,16.3);
    for(let i=0;i<7;i++){const p=slot(i,bx+.3,by-.2);place(i,p,1.2,t*14+i*.6,.7)}
    crown.visible=true;const p0=slot(0,bx+.3,by-.2);crown.position.set(p0.x+.1,p0.y+.65+.06*Math.sin(t*8),0);crown.scale.setScalar(1.3);
    CAM(1.4+Math.sin(k*1.1)*.5,13.6,13.2-.8*AT(0,1.3,k),2.4,13.5,0)}
  else{const k=t-14.2;DV(2.1,-.2,16.3);
    const C=V(3.2,13.8,0),R=2.3;
    star.forEach((b,i)=>{b.visible=true;const q=b.ph,f=b.fr,s=t*.9;const x=C.x+R*1.3*Math.sin(f[0]*s+q[0])*Math.cos(s*.5+i*.01);const y=C.y+R*.75*Math.sin(f[1]*s+q[1]);const z=R*Math.sin(f[2]*s+q[2]);b.position.set(x,y,z);b.rotation.set(0,s*2+q[0],Math.sin(t*9+i)*.5);b.scale.setScalar(1.1)});
    CAM(1.6+Math.sin(k*.9)*.6,13.8,12.4-.6*AT(0,2.5,k),3.0,13.7,0)}
}
