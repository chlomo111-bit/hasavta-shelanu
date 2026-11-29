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
// ---- למה כוורת בנויה משושים? (29.11) ----
const M=(c)=>new THREE.MeshLambertMaterial({color:c});
const BM=(c)=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide});
const mDk=M(0x2a1a10),mWd=M(0x8a5a2b),mLf=M(0x3FAE4B),mGray=M(0x6f8aa6),mWax=BM(0xFFC24B),mGrn=new THREE.MeshBasicMaterial({color:0x31D158}),mRed=new THREE.MeshBasicMaterial({color:0xFF3B30});
function box(w,h,d,m,x,y,z){const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x||0,y||0,z||0);return b}
const E2=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const AT=(a,b,t)=>E2((t-a)/(b-a));
function poly(pts,col,sc){const cx=pts.reduce((s,p)=>s+p[0],0)/pts.length,cy=pts.reduce((s,p)=>s+p[1],0)/pts.length;const sh=new THREE.Shape();pts.forEach((p,i)=>{const x=(p[0]-cx)*sc,y=(p[1]-cy)*sc;i?sh.lineTo(x,y):sh.moveTo(x,y)});sh.closePath();const m=new THREE.Mesh(new THREE.ShapeGeometry(sh),BM(col));m.position.set(cx,cy,0);return m}
const PAL=[0xFFC24B,0xFFAE2E,0xFFD36E,0xF59B1E,0xFFB84A];
function mkPanel(kind,W,H){const g=new THREE.Group();const back=box(W+.5,H+.5,.1,M(0x1c1208),0,0,-.1);g.add(back);const cells=[];
  const add=(pts,i)=>{const cx=pts.reduce((s,p)=>s+p[0],0)/pts.length,cy=pts.reduce((s,p)=>s+p[1],0)/pts.length;if(Math.abs(cx)>W/2||Math.abs(cy)>H/2)return;const m=poly(pts,PAL[i%5],.93);g.add(m);cells.push(m)};
  let i=0;
  if(kind==='hex'){const r=.62;for(let c=-6;c<=6;c++)for(let rr=-5;rr<=5;rr++){const cx=1.5*r*c,cy=Math.sqrt(3)*r*(rr+(Math.abs(c)%2)/2);const pts=[];for(let k=0;k<6;k++)pts.push([cx+r*Math.cos(k*Math.PI/3),cy+r*Math.sin(k*Math.PI/3)]);add(pts,i++)}}
  if(kind==='sq'){const s=.9;for(let c=-5;c<=5;c++)for(let rr=-4;rr<=4;rr++){const x=c*s,y=rr*s;add([[x-s/2,y-s/2],[x+s/2,y-s/2],[x+s/2,y+s/2],[x-s/2,y+s/2]],i++)}}
  if(kind==='tri'){const L=1.1,h=L*Math.sqrt(3)/2;for(let j=-5;j<=4;j++)for(let a=-7;a<=6;a++){const jo=(Math.abs(j)%2)*L/2,x0=a*L+jo,y0=j*h;add([[x0,y0],[x0+L,y0],[x0+L/2,y0+h]],i++);add([[x0+L/2,y0+h],[x0+L*1.5,y0+h],[x0+L,y0]],i++)}}
  if(kind==='circ'){const r=.46;for(let c=-6;c<=6;c++)for(let rr=-5;rr<=5;rr++){const x=c*1.0,y=rr*1.0;if(Math.abs(x)>W/2||Math.abs(y)>H/2)continue;const m=new THREE.Mesh(new THREE.CircleGeometry(r,20),BM(PAL[i++%5]));m.position.set(x,y,0);g.add(m);cells.push(m)}}
  cells.forEach((m,k)=>{m.userData.k=k;m.userData.o=Math.hypot(m.position.x,m.position.y)});g.userData.cells=cells;hive.add(g);g.visible=false;return g}
function grow(g,k){g.userData.cells.forEach(m=>{const d=(m.userData.o/5)*.5;m.scale.setScalar(E2((k-d)/.5)+.0001)})}
const pHex=mkPanel('hex',4.7,3.5),pHex2=mkPanel('hex',4.7,3.5),pSq=mkPanel('sq',4.7,3.5),pTri=mkPanel('tri',4.7,3.5),pCir=mkPanel('circ',4.7,3.5);
// formes égales en aire + barres de « mur »
const cmp=new THREE.Group();hive.add(cmp);cmp.visible=false;
const SK=.95,tL=1.5197*SK,sS=1*SK,hR=.6204*SK;
function wring(pts,col){const g=new THREE.Group();for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length];const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy);const s=box(l+.07,.09,.09,col,(a[0]+b[0])/2,(a[1]+b[1])/2,.06);s.rotation.z=Math.atan2(dy,dx);g.add(s)}return g}
const triP=[[-tL/2,-tL*Math.sqrt(3)/4],[tL/2,-tL*Math.sqrt(3)/4],[0,tL*Math.sqrt(3)/4]],sqP=[[-sS/2,-sS/2],[sS/2,-sS/2],[sS/2,sS/2],[-sS/2,sS/2]],hxP=[];for(let k=0;k<6;k++)hxP.push([hR*Math.cos(k*Math.PI/3),hR*Math.sin(k*Math.PI/3)]);
const cT=new THREE.Group(),cS=new THREE.Group(),cH=new THREE.Group();
cT.add(poly(triP,0xFFC24B,.96),wring(triP,M(0x3a2200)));cS.add(poly(sqP,0xFFAE2E,.96),wring(sqP,M(0x3a2200)));cH.add(poly(hxP,0xFFD36E,.96),wring(hxP,M(0x3a2200)));
cT.position.set(-1.75,0,0);cS.position.set(0,0,0);cH.position.set(1.75,0,0);cmp.add(cT,cS,cH);
const perim=[4.559,4.0,3.722],bars=[];[-1.75,0,1.75].forEach((x,i)=>{const l=perim[i]*.34;const b=box(l,.24,.12,i==2?mGrn:mWax,x,-1.5,0);cmp.add(b);bars.push(b)});
const tick=new THREE.Group();{const a=box(1.2,.38,.1,mGrn,.28,-.12,0);a.rotation.z=.9;const b=box(.38,.75,.1,mGrn,-.2,-.02,0);b.rotation.z=-.7;tick.add(a,b)}hive.add(tick);tick.visible=false;
// rouleau + « ? »
const scroll=new THREE.Group();{scroll.add(box(2.8,2.0,.1,M(0xF2E3B8),0,0,0));[-1,1].forEach(s=>{const c=new THREE.Mesh(new THREE.CylinderGeometry(.18,.18,2.2,10),mWd);c.position.set(s*1.4,0,0);scroll.add(c)});for(let i=0;i<4;i++)scroll.add(box(1.9-i*.2,.09,.06,mDk,0,.6-i*.36,.08));const hx=wring(hxP.map(p=>[p[0]*.5,p[1]*.5-.25]),mDk);scroll.add(hx)}
hive.add(scroll);scroll.visible=false;
const mQ=new THREE.Group();{mQ.add(box(.28,.28,.1,mWax,0,-.55,0));mQ.add(box(.28,.7,.1,mWax,0,0,0).clone());const t=box(.7,.26,.1,mWax,0,.55,0);mQ.add(t);const t2=box(.26,.4,.1,mWax,.22,.3,0);mQ.add(t2)}hive.add(mQ);mQ.visible=false;
// tableau + confettis
const board=new THREE.Group();{board.add(box(4.2,2.8,.12,M(0x1f4d36),0,0,0));board.add(box(4.5,3.1,.08,mWd,0,0,-.05));const hx=wring(hxP.map(p=>[p[0]*1.4,p[1]*1.4]),new THREE.MeshBasicMaterial({color:0xffffff}));board.add(hx)}
hive.add(board);board.visible=false;
const conf=[];for(let i=0;i<34;i++){const c=box(.16,.16,.04,new THREE.MeshBasicMaterial({color:[0xFFC24B,0xFF8FB8,0x8FD3FF,0x31D158,0xffffff][i%5]}),0,0,0);hive.add(c);c.visible=false;conf.push({m:c,vx:(((i*37)%17)/17-.5)*7,vy:2.5+((i*53)%11)/11*4,vz:(((i*29)%13)/13-.3)*3,r:i})}
// cellule de miel
const honey=new THREE.Group();{const c=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,.5,6),M(0xFFB020));c.rotation.x=Math.PI/2;honey.add(c);const d=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,.52,6),new THREE.MeshBasicMaterial({color:0xFFE07A}));d.rotation.x=Math.PI/2;d.position.z=.03;honey.add(d)}
hive.add(honey);honey.visible=false;
// requin + arbre
const shark=new THREE.Group();{shark.add(box(3.4,.9,1.0,mGray,0,0,0));const n=new THREE.Mesh(new THREE.ConeGeometry(.5,1.2,4),mGray);n.rotation.z=-Math.PI/2;n.position.x=2.2;shark.add(n);const f=new THREE.Mesh(new THREE.ConeGeometry(.42,1.1,3),mGray);f.position.set(0,.95,0);shark.add(f);const t=new THREE.Mesh(new THREE.ConeGeometry(.5,1.2,3),mGray);t.rotation.z=Math.PI/2;t.position.x=-2.2;shark.add(t);shark.add(box(.15,.15,.15,mDk,1.5,.2,.52))}
const tree=new THREE.Group();tree.add(box(.7,2.2,.7,mWd,0,1.1,0));tree.add(box(2.4,1.2,2.4,mLf,0,2.7,0));tree.add(box(1.6,1.0,1.6,M(0x2d8a3a),0,3.6,0));
hive.add(shark);hive.add(tree);shark.visible=false;tree.visible=false;
const ALL=[pHex,pHex2,pSq,pTri,pCir,cmp,tick,scroll,mQ,board,honey,shark,tree];
function hideAll(){ALL.forEach(o=>o.visible=false);conf.forEach(c=>c.m.visible=false)}
let tg;
function post(gt){
  const S=window.SH,t=S.t,a=amp(t);EV.form.k=1;tg=EV.form.tg;
  for(let i=0;i<30;i++)tg[i]=HID;
  giant.visible=true;hideAll();const bob=Math.sin(t*7)*.12*(.4+a);
  const DV=(s,x)=>dvora(V(x===undefined?-1.2:x,15.7+bob,0),FACE+.4+Math.sin(t*2.4)*.1,Math.sin(t*3)*.05,Math.sin(t*2.2)*.06,s,a,gt);
  const CAM=(cx,cy,cz,lx,ly,lz)=>{camera.position.set(cx,cy,cz);camera.lookAt(lx,ly,lz)};
  if(t<2.0){const k=AT(0,2.0,t);DV(3.0);pHex.visible=true;pHex.position.set(1.2,12.3,-.6);grow(pHex,.6+k*.9);CAM(Math.sin(t*.8)*.6,14.2,14.6-1.8*k,.5,13.6,0)}
  else if(t<4.7){const k=t-2.0;DV(2.8);
    if(k<1.4){pCir.visible=true;pCir.position.set(1.2,12.3,0);grow(pCir,AT(0,.6,k)*1.6);mRed.visible=true}
    else{pHex2.visible=true;pHex2.position.set(1.2,12.3,0);grow(pHex2,AT(1.4,2.4,k)*1.5);if(k>2.1){tick.visible=true;tick.position.set(3.8,14.2+Math.sin(k*5)*.08,.8);tick.scale.setScalar(1.1)}}
    CAM(1.2+Math.sin(k*.9)*.7,13.8,12.6-.4*Math.sin(k*.6),1.2,12.9,0)}
  else if(t<7.0){const k=t-4.7;DV(2.7);const P=k<.95?pTri:(k<1.55?pSq:pHex);P.visible=true;P.position.set(1.2,12.3,0);grow(P,AT(P===pTri?0:(P===pSq?.95:1.55),(P===pTri?.9:(P===pSq?1.4:2.2)),k)*1.5);
    CAM(1.2+Math.sin(k*1.1)*.7,13.8,12.4,1.2,12.9,0)}
  else if(t<10.7){const k=t-7.0;DV(2.7);cmp.visible=true;cmp.position.set(1.0,12.6,0);
    cT.scale.setScalar(.85+.15*AT(0,.5,k));cS.scale.setScalar(.85+.15*AT(.2,.7,k));cH.scale.setScalar(.85+.15*AT(.4,.9,k));
    bars.forEach((b,i)=>{b.scale.x=.001+AT(1.0+i*.25,1.8+i*.25,k)});
    if(k>3.0){tick.visible=true;tick.position.set(2.8,14.3,.8);tick.scale.setScalar(.9)}
    cH.scale.setScalar(1+.1*Math.sin(k*5)*(k>2.4?1:0));
    CAM(1.0+Math.sin(k*.8)*.6,13.9,12.4-.6*AT(0,3,k),1.0,12.9,0)}
  else if(t<13.9){const k=t-10.7;DV(2.9,-1.2);scroll.visible=true;scroll.position.set(1.6,12.4,0);scroll.rotation.set(0,Math.sin(k*1.4)*.35,Math.sin(k*2)*.05);scroll.scale.setScalar(.75+.15*AT(0,1,k));
    mQ.visible=k>.9;mQ.position.set(3.6,14.3+Math.sin(k*4)*.15,.5);mQ.scale.setScalar(1.3);
    CAM(1.0+Math.sin(k*.9)*.7,13.9,12.2-.4*Math.sin(k*.5),1.0,13.0,0)}
  else if(t<17.5){const k=t-13.9;DV(2.1,-1.6);board.visible=true;board.position.set(1.4,12.4,0);board.rotation.y=Math.sin(k*1.2)*.25;
    
    if(k>1.8){const q=k-1.8;conf.forEach(c=>{c.m.visible=true;c.m.position.set(1.4+c.vx*q*.5,13.0+c.vy*q-2.2*q*q,.5+c.vz*q*.4);c.m.rotation.set(q*3+c.r,q*4,q*5)})}
    CAM(1.2+Math.sin(k*.7)*.7,13.9,12.2-.8*AT(0,2,k),1.4,13.0,0)}
  else if(t<19.2){const k=t-17.5;DV(2.9,-1.2);honey.visible=true;honey.position.set(1.6,12.6+Math.sin(k*4)*.2,0);honey.rotation.z=k*.5;honey.scale.setScalar(1+.08*Math.sin(k*6));
    CAM(1.0+Math.sin(k*1.2)*.6,13.9,12.0,1.0,13.0,0)}
  else{const k=t-19.2;
    dvora(V(0+Math.sin(k*2)*.2,16.2+bob,0),FACE+Math.sin(k*2.4)*.12,Math.sin(k*3)*.05,Math.sin(k*2)*.08,k>2.6?2.6:2.0,a,gt);
    shark.visible=true;shark.position.set(-.5,12.4+Math.sin(k*3)*.2,0);shark.rotation.y=.3;shark.rotation.z=Math.sin(k*3)*.06;shark.scale.setScalar(.5);
    tree.visible=true;tree.position.set(1.9,11.6,0);tree.rotation.y=Math.sin(k)*.4;tree.scale.setScalar(.5);
    CAM(Math.sin(k*.6)*.6,13.8,12.4-1.0*E2(k/2),.4,13.2,0)}
}
