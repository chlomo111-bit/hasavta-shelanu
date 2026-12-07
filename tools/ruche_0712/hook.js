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
// ---- למה ציפורים לא מתחשמלות על חוט חשמל? (07.12) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c,o)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,transparent:o!==undefined,opacity:o===undefined?1:o});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
const sky=box(60,40,.1,BM(0x4FA9EE),2,13,-3.2);hive.add(sky);
const clouds=[];[[-6,16,-2.6,3.2],[2,10.5,-2.8,4],[9,15.5,-2.5,2.6],[14,11,-2.9,3.6],[-12,11.5,-2.7,3],[20,16.5,-2.6,3],[26,10.8,-2.8,3.4]].forEach(c=>{const g=new THREE.Group();g.add(box(c[3],.9,.2,BM(0xFFFFFF,.85),0,0,0));g.add(box(c[3]*.6,.7,.2,BM(0xFFFFFF,.85),c[3]*.2,.6,0));g.position.set(c[0],c[1],c[2]);g.bx=c[0];hive.add(g);clouds.push(g)});
const WY=12.6,W2=15.7;
const wire1=box(70,.12,.12,M(0x20242c),8,WY,0);hive.add(wire1);
const glow1=box(70,.3,.05,BM(0xFFC24B,.45),8,WY,-.08);hive.add(glow1);
const wire2=box(70,.12,.12,M(0x20242c),8,W2,0);hive.add(wire2);
const glow2=box(70,.3,.05,BM(0x2f8fff,.5),8,W2,-.08);hive.add(glow2);
const branch=box(70,.3,.3,M(0x6b4a2b),8,WY,0);hive.add(branch);
// poteau
const pole=box(.5,9,.5,M(0x5a4630),-6.5,WY-3,-.6);hive.add(pole);const arm=box(3.2,.25,.3,M(0x5a4630),-6.5,WY+.9,-.6);hive.add(arm);
const bodyM=M(0x24324f),headM=M(0x101a2e),beakM=M(0xFFB000),wingM=M(0x3a4f7a),legM=M(0xE08A1E);
const bird=new THREE.Group();bird.add(box(.8,.34,.34,bodyM,0,0,0));bird.add(box(.3,.28,.28,headM,.5,.07,0));bird.add(box(.2,.08,.1,beakM,.72,.04,0));bird.add(box(.3,.12,.12,wingM,-.55,.02,0));
const bw1=new THREE.Group(),bw2=new THREE.Group();bw1.add(box(.46,.08,.8,wingM,-.05,0,.4));bw2.add(box(.46,.08,.8,wingM,-.05,0,-.4));bird.add(bw1,bw2);
bird.add(box(.07,.36,.07,legM,-.1,-.34,.1));bird.add(box(.07,.36,.07,legM,.2,-.34,.1));
const eyeW=box(.1,.1,.06,BM(0xFFFFFF),.52,.12,.15);bird.add(eyeW);const eyeS=box(.14,.03,.06,BM(0x101a2e),.52,.12,.16);bird.add(eyeS);
const armWing=box(.34,1.6,.1,wingM,0,0,.2);armWing.visible=false;bird.add(armWing);
hive.add(bird);bird.visible=false;
const ymat=BM(0xFFC24B,.95),redm=BM(0xFF3B30),grm=BM(0x39D98A),whm=BM(0xFFFFFF,.95);
const dots=[];for(let i=0;i<26;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.16,8,8),ymat);hive.add(d);d.visible=false;dots.push(d)}
const feet=[0,1].map(()=>{const d=new THREE.Mesh(new THREE.SphereGeometry(.26,10,10),BM(0xFFC24B,.9));hive.add(d);d.visible=false;return d});
const eq=new THREE.Group();eq.add(box(1.3,.16,.1,ymat,0,.18,0));eq.add(box(1.3,.16,.1,ymat,0,-.18,0));hive.add(eq);eq.visible=false;
const bolt=new THREE.Group();bolt.add(box(.26,1.0,.1,ymat,-.12,.5,0).rotateZ(.5));bolt.add(box(.26,1.0,.1,ymat,.12,-.5,0).rotateZ(.5));bolt.add(box(.7,.22,.1,ymat,0,0,0));hive.add(bolt);bolt.visible=false;
const xr=new THREE.Group();const x1=box(2.0,.26,.1,redm,0,0,.1);x1.rotation.z=.78;const x2=box(2.0,.26,.1,redm,0,0,.1);x2.rotation.z=-.78;xr.add(x1,x2);hive.add(xr);xr.visible=false;
const ck=new THREE.Group();const c1=box(.3,.9,.1,grm,0,0,0);c1.rotation.z=-.7;c1.position.set(-.3,-.15,0);const c2=box(.3,1.6,.1,grm,.4,.2,0);c2.rotation.z=.7;ck.add(c1,c2);hive.add(ck);ck.visible=false;
const barA=box(.7,3.2,.4,M(0xFFC24B),0,14,0),barB=box(.7,1.8,.4,M(0xFFC24B),0,13.3,0),barD=box(.7,1.4,.4,BM(0xFF3B30,.95),0,14.9,0.01);
const base=box(5,.12,.4,M(0x333333),0,12.34,0);
const grp=new THREE.Group();grp.add(barA,barB,barD,base);hive.add(grp);grp.visible=false;
const dArr=new THREE.Group();dArr.add(box(.12,1.4,.1,whm,0,0,0));dArr.add(box(.5,.12,.1,whm,0,.7,0));dArr.add(box(.5,.12,.1,whm,0,-.7,0));hive.add(dArr);dArr.visible=false;
const EXR=new THREE.Group();EXR.add(box(.34,1.1,.1,redm,0,.5,0));EXR.add(box(.34,.34,.1,redm,0,-.3,0));hive.add(EXR);EXR.visible=false;
const sparks=[];for(let i=0;i<14;i++){const b=box(.2,.2,.1,ymat,0,0,0);hive.add(b);b.visible=false;sparks.push(b)}
const envs=[0,1].map(()=>{const g=new THREE.Group();g.add(box(.9,.6,.08,whm,0,0,0));const l=box(.55,.07,.09,ymat,-.2,.2,.02);l.rotation.z=-.55;const r=box(.55,.07,.09,ymat,.2,.2,.02);r.rotation.z=.55;g.add(l,r);hive.add(g);g.visible=false;return g});
const zs=[];for(let i=0;i<4;i++){const g=new THREE.Group();g.add(box(.5,.12,.08,ymat,0,.22,0));g.add(box(.5,.12,.08,ymat,0,-.22,0));const d=box(.6,.12,.08,ymat,0,0,0);d.rotation.z=.9;g.add(d);hive.add(g);g.visible=false;zs.push(g)}
function hideAll(){bird.visible=false;[dots,feet,sparks,zs,envs].forEach(a=>a.forEach(o=>o.visible=false));[eq,bolt,xr,ck,grp,dArr,EXR,wire2,glow2,branch].forEach(o=>o.visible=false);armWing.visible=false;eyeS.visible=false;eyeW.visible=true;wire1.visible=true;glow1.visible=true}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x,y)=>dvora(V((x===undefined?-1.0:x)+1.3,(y===undefined?15.2:y)+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy+.3,cz*.66);camera.lookAt(lx,ly+.3,lz)};
  clouds.forEach((c,i)=>{c.position.x=c.bx-t*(1.2+.3*(i%3))});
  sky.material.color.set(t>14.8?0x1a2550:0x4FA9EE);
  const BX=3.4,SC=2.2,BY=WY+.04+.5*SC;
  const sit=(extra)=>{bird.visible=true;bird.scale.setScalar(SC);bird.position.set(BX,BY+(extra||0)+.03*Math.sin(t*5),0);bird.rotation.set(0,0,0);bw1.rotation.x=.05;bw2.rotation.x=-.05};
  const flow=(speed)=>dots.forEach((d,i)=>{d.visible=true;const x=-8+((i*2.7+t*speed)%62);d.position.set(x,WY,.1);d.scale.setScalar(.9+.2*Math.sin(t*9+i))});
  if(t<1.5){DV(3.0);sit();flow(5);
    CAM(1.2+Math.sin(t*.9)*.5,13.4,12.6-.8*AT(0,1.5,t),2.4,13.4,0)}
  else if(t<3.5){const k=t-1.5;DV(1.9,.2,16.1);sit();flow(14);
    bolt.visible=true;bolt.position.set(6.4+Math.sin(k*3)*.3,14.4,.2);bolt.scale.setScalar(1.1);
    CAM(2.9+Math.sin(k*1.0)*.6,13.4,10.8-.8*AT(0,2,k),3.2,13.3,0)}
  else if(t<6.0){const k=t-3.5;DV(1.9,.2,16.1);sit();flow(8);
    feet.forEach((f,i)=>{f.visible=true;f.position.set(BX+(i?.2:-.1)*SC,WY+.15,.45);f.scale.setScalar(.9+.18*Math.sin(t*8+i))});
    if(k>1.1){eq.visible=true;eq.position.set(BX+.05,15.6,.2);eq.scale.setScalar(1.0+.08*Math.sin(t*8))}
    CAM(3.0+Math.sin(k*.9)*.4,13.2,8.6-1.6*AT(0,2.5,k),3.4,13.0,0)}
  else if(t<7.7){const k=t-6.0;DV(1.9,.2,16.1);sit();flow(8);
    bolt.visible=true;bolt.position.set(BX,15.3,.2);bolt.scale.setScalar(1.0);
    if(k>.25){xr.visible=true;xr.position.set(BX,15.3,.5);xr.scale.setScalar(AT(.25,.6,k)*1.1)}
    if(k>.9){ck.visible=true;ck.position.set(BX+2.4,13.4,.2);ck.scale.setScalar(AT(.9,1.2,k))}
    CAM(2.8+Math.sin(k*.8)*.7,13.4,10.6-.8*AT(0,1.7,k),3.2,13.4,0)}
  else if(t<10.3){const k=t-7.7;DV(2.1,-.2,16.3);
    grp.visible=true;grp.position.set(3.2,0,0);barA.position.x=-1.1;barB.position.x=1.1;barD.position.x=1.1;
    const sc=AT(.2,.8,k);barA.scale.y=sc||.01;barB.scale.y=sc||.01;barA.position.y=12.4+1.6*sc;barB.position.y=12.4+.9*sc;
    barD.visible=k>1.6;barD.scale.y=AT(1.6,2.2,k)||.01;barD.position.y=14.2+.7*barD.scale.y;
    if(k>1.5){dArr.visible=true;dArr.position.set(3.2+1.1+.9,14.9,0.1);dArr.scale.setScalar(AT(1.5,2,k))}
    CAM(2.8+Math.sin(k*.9)*.6,13.9,11.4-.6*AT(0,2.4,k),3.2,13.9,0)}
  else if(t<12.5){const k=t-10.3;DV(1.9,.2,16.6);
    wire2.visible=true;glow2.visible=true;sit();
    const ex=AT(10.45-10.3,11.7-10.3,k);armWing.visible=true;armWing.rotation.z=.25-.3*ex;{const sy=.25+.5*ex;armWing.scale.y=sy;armWing.position.set(-.1+.0*ex,.89-.8*sy,.2)}
    flow(8);
    if(k>1.35){EXR.visible=true;EXR.position.set(BX+2.6,W2+.2,.3);EXR.scale.setScalar(1.25+.15*Math.sin(t*14));
      sparks.forEach((b,i)=>{b.visible=true;const p=((t*2.4+i*.17)%1);const an=i*.9;b.position.set(BX-.2+Math.cos(an)*p*1.3,W2-.1+Math.sin(an)*p*1.0,.3);b.scale.setScalar(1-p)})}
    CAM(2.9+Math.sin(k*1.0)*.7,13.9,10.8-.8*AT(0,2,k),3.2,13.8,0)}
  else if(t<14.8){const k=t-12.5;DV(2.1,-.2,16.3);sit();flow(7);
    envs.forEach((e,i)=>{const u=((k*.55+i*.5)%1);e.visible=k>.25;e.position.set(BX+.8+u*4.4,15.0+Math.sin(u*3.1)*2.2+i*.4,.4);e.rotation.z=Math.sin(u*6)*.25;e.scale.setScalar(.8+.9*u)});
    CAM(2.0+Math.sin(k*1.1)*.6,13.9,12.2-.8*AT(0,2,k),3.6,14.0,0)}
  else{const k=t-14.8;DV(2.1,-.2,16.3);
    wire1.visible=false;glow1.visible=false;branch.visible=true;branch.position.y=WY;
    bird.visible=true;bird.scale.setScalar(SC);bird.position.set(BX,BY+.02,0);bird.rotation.set(0,0,Math.sin(t*1.6)*.05);eyeW.visible=false;eyeS.visible=true;bw1.rotation.x=.05;bw2.rotation.x=-.05;
    zs.forEach((z,i)=>{const p=((k*.35+i*.25)%1);z.visible=true;z.position.set(BX+1.3+p*1.2,BY+.9+p*2.2,.3);z.scale.setScalar(.6+.7*p)});
    CAM(2.0+Math.sin(k*.9)*.5,13.7,11.8-.6*AT(0,2.5,k),3.2,13.5,0)}
}
