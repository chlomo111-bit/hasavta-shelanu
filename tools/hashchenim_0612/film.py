"""השכנים 06.12 : « איך דוד שמש מחמם מים בלי משאבה ? » : toit, soleil, capteur incliné, réservoir plus haut, thermosiphon, skyline israélien.
Usage : DSF=1.2 python3 film.py <node_modules> <dossier> <plan> <t0> <t1> [fps]   (temps global en secondes)
Phases (secondes) lues dans phases.json : {"sun":a,"hot":b,"cold":c,"sky":d,"end":e,"D":D}"""
import sys, os, re, json
from playwright.sync_api import sync_playwright
NM, OUT, SHOT, T0, T1 = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
FPS = int(sys.argv[6]) if len(sys.argv) > 6 else 30
AMPS = json.load(open('amp.json')) if os.path.exists('amp.json') else []
PH = json.load(open('phases.json'))
os.makedirs(OUT, exist_ok=True)
CHAR_JS = re.search(r"CHAR_JS = r'''(.*?)'''", open('/home/claude/thenoise/tools/film3d.py').read(), re.S).group(1)
HTML = """<!doctype html><html><head><meta charset=utf-8><style>html,body{margin:0;background:#000;overflow:hidden}canvas{display:block}</style></head><body>
<script src="http://local/three.min.js"></script><script>""" + CHAR_JS + r"""</script><script>
const PH=__PH__;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(window.devicePixelRatio);R.setSize(540,960);document.body.prepend(R.domElement);
const scene=new THREE.Scene();
const sc=document.createElement('canvas');sc.width=4;sc.height=256;const sg=sc.getContext('2d');const gr=sg.createLinearGradient(0,0,0,256);
gr.addColorStop(0,'#2f7fe0');gr.addColorStop(.55,'#78bdf2');gr.addColorStop(1,'#ffe6b0');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
scene.add(new THREE.Mesh(new THREE.SphereGeometry(900,32,16),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),side:THREE.BackSide,fog:false})));
const camera=new THREE.PerspectiveCamera(60,540/960,.1,2000);scene.add(camera);
scene.add(new THREE.HemisphereLight(0xffffff,0x9a8a70,.85));
const sunL=new THREE.DirectionalLight(0xfff0d8,.7);sunL.position.set(-40,70,60);scene.add(sunL);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const B=(c)=>new THREE.MeshBasicMaterial({color:c});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const lerp=(a,b,k)=>a+(b-a)*k;
const KEY=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1];if(t<=b[0]){const k=E((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k))}}return ks[ks.length-1].slice(1)};
// ---- immeuble principal (5 étages) , toit à y=RY
const FH=3.4,W=12,DP=8,NF=5,RY=NF*FH;
const WALLS=[0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A];
for(let f=0;f<NF;f++){const y=f*FH;box(W,FH-.2,DP,M(WALLS[f]),0,y+FH/2,0);
  for(let k=-2;k<=2;k++){box(1.1,1.3,.1,M(0x6aa6d8,0x6aa6d8,.15),k*2.2,y+1.9,DP/2+.05)}}
box(W+.8,.5,DP+.8,M(0x9a95b8),0,RY+.25,0);
// ---- fond : ground + autres immeubles bas
box(300,.4,300,M(0xd9c9a0),0,-.2,0);
// ---- capteur incliné (gauche) + réservoir plus HAUT (droite)
const TILT=.52; // radians
const colG=new THREE.Group();colG.position.set(-2.2,RY+.5,0);colG.rotation.z=-TILT;scene.add(colG);// pente montante vers la droite
const panelMat=new THREE.MeshStandardMaterial({color:0x1d3b78,roughness:.35,emissive:0x000000,emissiveIntensity:1});
box(5.0,.28,3.4,M(0xcfd3de),0,0,0,colG);
const panel=box(4.6,.12,3.0,panelMat,0,.18,0,colG);
for(let i=-4;i<=4;i++)box(.04,.14,3.0,B(0x9fc4ff),i*.5,.2,0,colG);
for(let j=-2;j<=2;j++)box(4.6,.14,.03,B(0x9fc4ff),0,.2,j*.6,colG);
// support
box(.3,2.2,.3,M(0x8d86a8),-3.4,RY+1.4,1.2);box(.3,3.0,.3,M(0x8d86a8),-1.0,RY+1.9,1.2);

// ---- positions (monde)
const GY=RY+2.2; colG.position.y=GY;
const cb=[-2.2-Math.cos(TILT)*2.3,GY-Math.sin(TILT)*2.3];
const ct=[-2.2+Math.cos(TILT)*2.3,GY+Math.sin(TILT)*2.3];
// supports
box(.3,GY-RY-.5-.6,.3,M(0x8d86a8),-3.6,RY+.5+(GY-RY-1.1)/2,0);box(.3,GY-RY+.2,.3,M(0x8d86a8),-.8,RY+.5+(GY-RY-.3)/2,0);
// ---- réservoir (דוד) HORIZONTAL, plus haut que le capteur
const TX=2.6,TY=RY+5.6,TZ=1.0;
const tank=new THREE.Mesh(new THREE.CylinderGeometry(.95,.95,3.2,32),new THREE.MeshStandardMaterial({color:0xeae7f2,roughness:.5,transparent:true,opacity:.38}));tank.rotation.z=Math.PI/2;tank.position.set(TX,TY,TZ);scene.add(tank);
const tankIn=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,3.3,32),new THREE.MeshStandardMaterial({color:0x3aa0ff,emissive:0x1060c0,emissiveIntensity:.4}));tankIn.rotation.z=Math.PI/2;tankIn.position.set(TX,TY,TZ+.0);scene.add(tankIn);
box(.3,2.6,.3,M(0x8d86a8),TX-1.0,RY+.5+(TY-1-RY-.5)/2+.25,TZ);box(.3,2.6,.3,M(0x8d86a8),TX+1.0,RY+.5+(TY-1-RY-.5)/2+.25,TZ);
// ---- tuyaux
const PZ=1.0,PR=.17;
const cold=new THREE.Color(0x3aa0ff),hot=new THREE.Color(0xff6a10);
function mkPath(pts){const segs=[];let L=0;const N=[];for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];N.push(Math.hypot(b[0]-a[0],b[1]-a[1]));L+=N[N.length-1]}
 let acc=0;for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];const l=N[i];const n=Math.max(1,Math.round(l/.4));for(let k=0;k<n;k++){const u0=k/n,u1=(k+1)/n;const x0=a[0]+(b[0]-a[0])*u0,y0=a[1]+(b[1]-a[1])*u0,x1=a[0]+(b[0]-a[0])*u1,y1=a[1]+(b[1]-a[1])*u1;
  const horiz=Math.abs(b[0]-a[0])>Math.abs(b[1]-a[1]);const len=Math.hypot(x1-x0,y1-y0)+.02;
  const m=new THREE.MeshStandardMaterial({color:0x3aa0ff,emissive:0x1060c0,emissiveIntensity:.3,roughness:.4});
  const me=new THREE.Mesh(new THREE.BoxGeometry(horiz?len:PR*2,horiz?PR*2:len,PR*2),m);me.position.set((x0+x1)/2,(y0+y1)/2,PZ);scene.add(me);
  segs.push({m,s:(acc+l*(u0+u1)/2)/L})}acc+=l}
 return {segs,L,pts,N}}
const posOn=(P,u)=>{let d=u*P.L;for(let i=0;i<P.N.length;i++){if(d<=P.N[i]||i==P.N.length-1){const k=Math.min(1,d/P.N[i]);const a=P.pts[i],b=P.pts[i+1];return[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k]}d-=P.N[i]}return P.pts[P.pts.length-1]};
// chemin chaud : bas du capteur -> haut du capteur -> tuyau -> réservoir
const HOTP=mkPath([[ct[0],ct[1]],[ct[0],TY+.5],[TX-1.5,TY+.5]]);
// chemin froid : bas du réservoir -> descente -> retour sous le capteur
const COLDP=mkPath([[TX+.6,TY-.95],[TX+.6,RY+.9],[cb[0]-.2,RY+.9],[cb[0]-.2,cb[1]]]);
// ---- soleil
const SUN=new THREE.Mesh(new THREE.SphereGeometry(3.0,24,16),B(0xffd23a));SUN.position.set(-8,RY+13.5,-6);scene.add(SUN);
const rays=[];for(let i=0;i<14;i++){const r=box(.5,4.2,.3,B(0xffe27a),0,0,0);r.visible=true;rays.push(r)}
const beams=[];for(let i=0;i<7;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.22,10,8),B(0xfff3a0));scene.add(b);beams.push(b)}
// ---- blobs d'eau
const hb=[];for(let i=0;i<9;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.26,12,10),B(0xff8a1a));p.visible=false;scene.add(p);hb.push(p)}
const cbl=[];for(let i=0;i<7;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.24,12,10),B(0x5ab4ff));p.visible=false;scene.add(p);cbl.push(p)}
// ---- skyline : petits immeubles avec leur propre capteur + réservoir
const SK=[];[[-17,-6,6],[-10,-14,8],[12,-8,7],[19,-12,9],[-3,-24,10],[6,-20,7]].forEach(([x,z,h],i)=>{
 const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);const H=h*FH*.8;
 box(7,H,6,M(WALLS[i%5]),0,H/2,0,g);box(7.6,.4,6.6,M(0x9a95b8),0,H+.2,0,g);
 const cg=new THREE.Group();cg.position.set(-1.4,H+1.2,0);cg.rotation.z=TILT;g.add(cg);box(3,.2,2.4,M(0x1d3b78,0x3a6ad0,.4),0,0,0,cg);
 const tk=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,1.8,20),M(0xeae7f2));tk.rotation.z=Math.PI/2;tk.position.set(1.4,H+2.9,0);g.add(tk);
 box(.15,1.7,.15,M(0x8d86a8),1.4,H+1.8,0,g);
 g.scale.setScalar(0.001);SK.push({g,t0:PH.sky+i*.28})});
// ---- narrateur
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.3);NARR.g.position.set(4.9,RY+.5,3.4);NARR.g.rotation.y=-.5;
const CAM=[
[0,   8,RY+7,20.5,  -1,RY+4,0],
[1.8, -1,RY+6.5,13.5, -3,RY+3.2,0],
[3.5, -6.5,RY+4.6,9.5, -2.4,RY+3,0],
[4.6, -1.5,RY+7,11, 0,RY+4.6,0],
[5.9, 4.5,RY+8.4,10.5, 2.5,RY+5.6,0],
[6.7, 6.5,RY+3.8,9.5, 2.9,RY+2.6,0],
[7.8, -1,RY+5.2,16, -1,RY+3.6,0],
[9.1, 4,RY+8,26, 0,RY+4,-4],
[10.4, 1,RY+11,38, 0,RY+4,-10],
[11.8, -9,RY+9,23, -1,RY+4,0],
[13.0, 0,RY+7,17, 0,RY+3.6,0],
[14.4, 5.5,RY+7.5,16.5, 1,RY+4,0],
[PH.D, 8.3,RY+7.2,20.3, -1,RY+4,0]];
window.F=function(o){const tg=o.tg,am=o.amp||0;const FD=1-E((tg-(PH.D-1.3))/1.2);
 // chaleur du capteur
 const heat=E((tg-PH.sun)/(PH.hot-PH.sun+.6))*FD;
 const hc=new THREE.Color(0x1d3b78).lerp(new THREE.Color(0xff7a1a),heat);panelMat.color.copy(hc);panelMat.emissive.copy(new THREE.Color(0x000000).lerp(new THREE.Color(0xff4a00),heat));panelMat.emissiveIntensity=.55*heat;
 // soleil + rayons
 SUN.scale.setScalar(1+.05*Math.sin(tg*4));
 rays.forEach((r,i)=>{const a=i/rays.length*Math.PI*2+tg*.5;const d=3.9+.35*Math.sin(tg*5+i);r.position.set(SUN.position.x+Math.cos(a)*d,SUN.position.y+Math.sin(a)*d,SUN.position.z);r.rotation.z=a-Math.PI/2});
 // photons : du soleil vers le capteur
 beams.forEach((b,i)=>{const on=tg>=PH.sun-.4&&tg<PH.hot+1.5;b.visible=on;if(on){const k=((tg*.7+i/7)%1);const tx=-2.2+(i%3-1)*1.2,ty=GY+.5;b.position.set(lerp(SUN.position.x,tx,k),lerp(SUN.position.y,ty,k),lerp(SUN.position.z,0.8,k))}});
 // eau chaude : monte du capteur vers le réservoir
 const hotOn=tg>=PH.hot-.2;const frH=Math.min(1,(tg-PH.hot)/ (PH.cold-PH.hot-.3))*FD;
 HOTP.segs.forEach(sg=>{const T=(sg.s<frH)?1:0;sg.m.color.copy(cold).lerp(hot,T);sg.m.emissive.copy(new THREE.Color(0x1060c0)).lerp(new THREE.Color(0xff3a00),T);sg.m.emissiveIntensity=.35+.3*T});
 hb.forEach((p,i)=>{p.visible=hotOn;if(hotOn){const u=((tg*.30+i/9)%1);// capteur (0..) puis tuyau
   if(u<.55){const k=u/.55;p.position.set(lerp(cb[0],ct[0],k),lerp(cb[1],ct[1],k)+.4,.3)}else{const q=posOn(HOTP,(u-.55)/.45);p.position.set(q[0],q[1],PZ)}}});
 // eau froide : descend du réservoir
 const coldOn=tg>=PH.cold;const frC=Math.min(1,(tg-PH.cold)/(PH.sky-PH.cold-.4));
 COLDP.segs.forEach(sg=>{const T=(coldOn&&sg.s<frC)?0:0.0;sg.m.color.copy(cold);sg.m.emissiveIntensity=.35+(coldOn&&sg.s<frC?.3:0)});
 cbl.forEach((p,i)=>{p.visible=coldOn;if(coldOn){const q=posOn(COLDP,((tg*.28+i/7)%1));p.position.set(q[0],q[1],PZ)}});
 // réservoir : se réchauffe
 tankIn.material.color.copy(cold).lerp(hot,E((tg-PH.hot-1)/3)*.85*FD);tankIn.material.emissive.copy(new THREE.Color(0x1060c0)).lerp(new THREE.Color(0xff3a00),E((tg-PH.hot-1)/3)*.85*FD);
 // skyline
 SK.forEach(s=>{const k=E((tg-s.t0)/.4)*FD;const ov=1+.18*Math.sin(Math.min(1,(tg-s.t0)/.5)*Math.PI);s.g.scale.setScalar(Math.max(.001,k*ov))});
 NARR.y0=RY+.5;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 if(tg>PH.end&&tg<PH.D){const k=E((tg-PH.end)/.3);NARR.aR.rotation.z=-(.12+1.2*k);NARR.aR.rotation.x=-.2-.5*k}
 const c=KEY(tg,CAM);camera.position.set(c[0],c[1],c[2]);camera.lookAt(c[3],c[4],c[5]);R.render(scene,camera)};
window.ready=true;
</script></body></html>"""
HTML=HTML.replace('__PH__',json.dumps(PH))
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=float(os.environ.get('DSF', 1.2)))
    pg.route('http://local/three.min.js', lambda r: r.fulfill(path=f'{NM}/three/build/three.min.js', content_type='text/javascript'))
    pg.route('http://local/', lambda r: r.fulfill(body=HTML, content_type='text/html'))
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://local/'); pg.wait_for_function('window.ready===true', timeout=60000); pg.wait_for_timeout(300)
    i0 = int(round(T0 * FPS)); i1 = int(round(T1 * FPS))
    frames = [int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else range(i0, i1)
    for i in frames:
        tg = i / FPS
        pg.evaluate('o=>F(o)', {'shot': SHOT, 'tg': tg, 'amp': AMPS[min(len(AMPS) - 1, i)] if AMPS else 0})
        pg.screenshot(path=f'{OUT}/f{i - i0:04d}.jpg', type='jpeg', quality=90, timeout=240000)
    print(SHOT, 'images', len(list(frames)), 'erreurs', errs[:5]); b.close()
