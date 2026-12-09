"""השכנים 09.12 : « למה הצינורות דופקים כשסוגרים ברז ? » : robinet, tuyau dans le mur, coup de bélier, chambre d'air.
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
gr.addColorStop(0,'#3b3a6e');gr.addColorStop(.6,'#7a6aa8');gr.addColorStop(1,'#f3c98f');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
scene.add(new THREE.Mesh(new THREE.SphereGeometry(900,32,16),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),side:THREE.BackSide,fog:false})));
const camera=new THREE.PerspectiveCamera(60,540/960,.1,2000);scene.add(camera);
scene.add(new THREE.HemisphereLight(0xffffff,0x9a8a70,.9));
const sunL=new THREE.DirectionalLight(0xfff0d8,.7);sunL.position.set(-20,40,60);scene.add(sunL);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const B=(c)=>new THREE.MeshBasicMaterial({color:c});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const lerp=(a,b,k)=>a+(b-a)*k;
const KEY=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1];if(t<=b[0]){const k=E((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k))}}return ks[ks.length-1].slice(1)};
// ---- pièce : sol, mur arrière (il VIBRE), plinthe
box(80,.4,60,M(0xcdb58a),0,-.2,6);
const WALL=new THREE.Group();scene.add(WALL);
box(34,14,.6,M(0xF6D6A8),0,6.6,-1.2,WALL);
box(34,.5,.7,M(0xb89a6a),0,.25,-1.0,WALL);
for(let k=-8;k<=8;k++)box(.05,14,.02,M(0xe3c08a),k*2,6.6,-.88,WALL);
// ---- tuyau : arrivée en haut à droite -> descend -> horizontal -> robinet à gauche
const PR=.26,PZ=0;
const PTS=[[4.6,9.6],[4.6,3.4],[-5.0,3.4]];
const PATH=(()=>{const N=[];let L=0;for(let i=0;i<PTS.length-1;i++){const a=PTS[i],b=PTS[i+1];N.push(Math.hypot(b[0]-a[0],b[1]-a[1]));L+=N[N.length-1]}return {N,L}})();
// u=0 : arrivée (haut), u=1 : robinet
const posOn=(u)=>{let d=u*PATH.L;for(let i=0;i<PATH.N.length;i++){if(d<=PATH.N[i]||i==PATH.N.length-1){const k=Math.min(1,d/PATH.N[i]);const a=PTS[i],b=PTS[i+1];return[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k]}d-=PATH.N[i]}return PTS[PTS.length-1]};
const segs=[];
(function(){let acc=0;for(let i=0;i<PTS.length-1;i++){const a=PTS[i],b=PTS[i+1];const l=PATH.N[i];const n=Math.max(1,Math.round(l/.5));for(let k=0;k<n;k++){const u0=k/n,u1=(k+1)/n;const x0=a[0]+(b[0]-a[0])*u0,y0=a[1]+(b[1]-a[1])*u0,x1=a[0]+(b[0]-a[0])*u1,y1=a[1]+(b[1]-a[1])*u1;
 const horiz=Math.abs(b[0]-a[0])>Math.abs(b[1]-a[1]);const len=Math.hypot(x1-x0,y1-y0)+.03;
 const m=new THREE.MeshStandardMaterial({color:0x3aa0ff,emissive:0x1060c0,emissiveIntensity:.3,roughness:.4});
 const me=new THREE.Mesh(new THREE.BoxGeometry(horiz?len:PR*2,horiz?PR*2:len,PR*2),m);me.position.set((x0+x1)/2,(y0+y1)/2,PZ);scene.add(me);
 segs.push({m,me,s:(acc+l*(u0+u1)/2)/PATH.L,bx:(x0+x1)/2,by:(y0+y1)/2})}acc+=l}})();
// colliers (supports) qui cognent contre le mur
const CL=[];[[-2.2,3.4],[1.6,3.4],[4.6,6.2],[4.6,8.6]].forEach(([x,y])=>{const c=box(.7,.7,.9,M(0x8d86a8),x,y,-.35);CL.push(c)});
// ---- évier + robinet
box(4.6,.5,3,M(0xeae7f2),-5.6,1.5,.8);box(.4,1.5,2.6,M(0xcfd3de),-7.6,.75,.8);
const VALVE=new THREE.Group();VALVE.position.set(-5.0,3.4,0);scene.add(VALVE);
box(.9,.9,.9,M(0xc8ccd8),0,0,0,VALVE);box(.35,.9,.35,M(0xc8ccd8),0,-.8,0,VALVE);
const HANDLE=new THREE.Group();HANDLE.position.set(0,.55,0);VALVE.add(HANDLE);box(1.5,.28,.3,M(0xFFC24B),.5,.1,0,HANDLE);
// flux d'eau qui tombe dans l'évier
const FALL=[];for(let i=0;i<8;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.17,10,8),B(0x7bc4ff));p.visible=false;scene.add(p);FALL.push(p)}
// ---- gouttes dans le tuyau
const NB=22;const bl=[];for(let i=0;i<NB;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.2,10,8),B(0xbfe4ff));scene.add(p);bl.push(p)}
// ---- chambre d'air (tube vertical branché sur le tuyau)
const CX=-1.6,CH=3.0;
const CG=new THREE.Group();CG.position.set(CX,3.4+.3,0);scene.add(CG);CG.scale.setScalar(.001);
const shell=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,CH,28),new THREE.MeshStandardMaterial({color:0xdfe9ff,transparent:true,opacity:.28,roughness:.2}));shell.position.y=CH/2;CG.add(shell);
const cap=new THREE.Mesh(new THREE.SphereGeometry(.62,28,14,0,Math.PI*2,0,Math.PI/2),new THREE.MeshStandardMaterial({color:0xdfe9ff,transparent:true,opacity:.28}));cap.position.y=CH;CG.add(cap);
const AIR=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,CH,24),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.85}));AIR.position.y=CH/2;CG.add(AIR);
const WAT=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,1,24),new THREE.MeshBasicMaterial({color:0x3aa0ff}));CG.add(WAT);
// ---- onde de choc + étoiles d'impact
const SHK=new THREE.Mesh(new THREE.TorusGeometry(.62,.2,10,24),B(0xff3b2e));SHK.visible=false;scene.add(SHK);
const SHK2=new THREE.Mesh(new THREE.SphereGeometry(.5,14,10),new THREE.MeshBasicMaterial({color:0xffb020,transparent:true,opacity:.6}));SHK2.visible=false;scene.add(SHK2);
const STARS=[];for(let i=0;i<6;i++){const s=new THREE.Mesh(new THREE.OctahedronGeometry(.6,0),B(0xffd23a));s.visible=false;s.scale.set(1,1,.2);scene.add(s);STARS.push(s)}
// ---- narrateur
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.3);NARR.g.position.set(-6.5,0,2.8);NARR.g.rotation.y=.45;
// ---- événements : [temps de fermeture, amplitude]
const OPEN=[[0,PH.close1],[PH.open2,PH.close2],[PH.open3,PH.close3]];
const isOpen=t=>OPEN.some(([a,b])=>t>=a&&t<b);
const SHOCKS=[[PH.close1,1.0],[PH.close2,.22],[PH.close3,1.0]];
const KNOCK=[];// instants de coups
SHOCKS.forEach(([t,a])=>{[0,.55,1.15,1.7].forEach((d,i)=>KNOCK.push([t+.2+d,a*(1-.18*i)]))});
const CAM=[
[0,   -4.0,2.9,8.2,  -5.4,2.6,0],
[1.7, -1,3.7,9.5,    -3,3.4,0],
[3.4, -5.4,3.2,5.4,  -5,3.0,0],
[4.4, -2.5,4.4,8.6,  -1,3.5,0],
[6.4, 2.5,5.2,11.5,  0,3.9,0],
[8.1, -3.4,3.6,6.8,  -3.4,3.4,0],
[9.9, -2.6,5.1,8.4,  -1.6,4.6,0],
[11.5,-1.8,4.6,5.8,  -1.6,4.3,0],
[13.8,-2.2,4.6,5.5,  -1.6,4.4,0],
[15.1,-1.5,4.4,9.5,  -1,3.6,0],
[16.4,-4.2,3.4,9.5,  -6.2,2.6,2],
[19.2,-3.6,3.2,10.5,  -5.6,2.6,2],
[PH.D,-1.5,3.9,13.5,  -2,3.2,0]];
window.F=function(o){const tg=o.tg,am=o.amp||0;const FD=1-E((tg-(PH.D-.8))/.8);
 // vibration du mur + colliers
 let kn=0;KNOCK.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<.35)kn=Math.max(kn,a*Math.exp(-d*9))});
 WALL.position.x=Math.sin(tg*70)*.09*kn;WALL.position.y=Math.cos(tg*83)*.06*kn;
 CL.forEach((c,i)=>{c.position.z=-.35+Math.sin(tg*60+i)*.1*kn});
 // blobs : avancent seulement si le robinet est ouvert
 const op=isOpen(tg);
 const sp=(function(){let s=0;for(const [a,b] of OPEN){if(tg>=a)s+=Math.min(tg,b)-a;} return s})();
 bl.forEach((p,i)=>{const u=((sp*.33+i/NB)%1);const q=posOn(Math.min(.985,u));p.position.set(q[0],q[1]+Math.sin(tg*40+i)*.03*kn,PZ+.05);p.scale.setScalar(op?1:1+.18*Math.sin(tg*55+i)*(kn>.05?1:0)+(op?0:.0))});
 // chute d'eau dans l'évier
 FALL.forEach((p,i)=>{p.visible=op;if(op){const k=((tg*1.6+i/8)%1);p.position.set(-5.0,2.9-k*1.5,0)}});
 // robinet : poignée
 const hClose=[PH.close1,PH.close2,PH.close3],hOpen=[PH.open2,PH.open3];
 let ang=0;if(tg<PH.close1)ang=0;else{ang=1.35;if(tg>=PH.open2&&tg<PH.close2)ang=1.35*(1-E((tg-PH.open2)/.25));if(tg>=PH.close2&&tg<PH.open3)ang=1.35*E((tg-PH.close2)/.25);if(tg>=PH.open3&&tg<PH.close3)ang=1.35*(1-E((tg-PH.open3)/.25));if(tg>=PH.close3)ang=1.35*E((tg-PH.close3)/.25);
  // premier tour (fermeture 1)
  if(tg<PH.open2)ang=1.35*E((tg-PH.close1)/.25)}
 HANDLE.rotation.z=-ang;
 // couleur des segments : bleu, rouge au passage de l'onde
 const sh=[];SHOCKS.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<1.5){sh.push([d/1.3,a])}});
 segs.forEach(sg=>{let h=0;SHOCKS.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<1.7){const front=d*.9;const dist=Math.abs((1-sg.s)-front*1.0);h=Math.max(h,a*Math.max(0,1-dist*2.0)*Math.exp(-d*1.0))}});
  sg.m.color.setRGB(.23+.77*h,.63-.4*h,1-.8*h);sg.m.emissive.setRGB(.06+.9*h,.38-.3*h,.75-.7*h);sg.m.emissiveIntensity=.3+.8*h;
  sg.me.position.x=sg.bx+Math.sin(tg*75+sg.s*20)*.08*kn;sg.me.position.y=sg.by+Math.cos(tg*66+sg.s*20)*.07*kn;});
 // onde de choc : anneau rouge qui court vers l'arrivée (haut)
 let any=false;SHOCKS.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<1.5){any=true;const u=Math.max(0,1-d*.9*1.0);const q=posOn(u);SHK.visible=true;SHK.position.set(q[0],q[1],PZ);SHK.scale.setScalar(1.3+a*1.8);
   const horizontal=u>(PATH.N[0]/PATH.L);SHK.rotation.set(0,horizontal?Math.PI/2:0,0);if(!horizontal)SHK.rotation.set(Math.PI/2,0,0);SHK.material.color.setRGB(1,.25+.3*(1-a),.2);
   SHK2.visible=true;SHK2.position.copy(SHK.position);SHK2.scale.setScalar((.6+d*.9)*a+.15);SHK2.material.opacity=.5*a*Math.max(0,1-d/1.3)}});
 if(!any){SHK.visible=false;SHK2.visible=false}
 // étoiles d'impact sur le mur (aux colliers)
 STARS.forEach((s,i)=>{let v=0;KNOCK.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<.4)v=Math.max(v,a*(1-d/.4))});const c=CL[i%CL.length];s.visible=v>.08;if(s.visible){s.position.set(c.position.x+(i%2?.9:-.9),c.position.y+(i%3-1)*.9,.9);s.scale.set(v*1.0+.2,v*1.0+.2,.15);s.rotation.z=i+tg*3}});
 // chambre d'air
 const tc=tg-PH.chamber;const ck=E(tc/.5)*(tg<PH.D?1:0);const ov=1+.25*Math.sin(Math.min(1,Math.max(0,tc)/.5)*Math.PI);CG.scale.setScalar(tc<0?.001:Math.max(.001,ck*ov));
 // compression de l'air au 2e choc, puis eau qui monte (l'air disparaît)
 let comp=0;{const d=tg-PH.close2;if(d>=0&&d<.9)comp=Math.sin(d/.9*Math.PI)*.22}
 const lvl=E((tg-PH.fill0)/(PH.fill1-PH.fill0));// 0 -> 1
 const wh=Math.max(.001,lvl*CH);WAT.scale.y=wh;WAT.position.y=wh/2;
 const ah=Math.max(.001,(CH-wh)*(1-comp));AIR.scale.y=ah/CH;AIR.position.y=wh+ah/2;AIR.visible=ah>.02;
 // narrateur
 NARR.y0=0;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 if(tg>PH.end&&tg<PH.D){const k=E((tg-PH.end)/.3);NARR.aR.rotation.z=-(.12+1.2*k);NARR.aR.rotation.x=-.2-.5*k}
 const c=KEY(tg,CAM);const sx=Math.sin(tg*61)*.12*kn,sy=Math.cos(tg*53)*.09*kn;camera.position.set(c[0]+sx,c[1]+sy,c[2]);camera.lookAt(c[3],c[4],c[5]);R.render(scene,camera)};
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
