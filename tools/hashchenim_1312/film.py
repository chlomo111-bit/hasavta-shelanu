"""השכנים 10.12 : « למה שומעים את הצעדים של השכן מלמעלה ? » : coupe d'immeuble, pas -> dalle -> structure, mur épais.
Usage : DSF=1.2 python3 film.py <node_modules> <dossier> <plan> <t0> <t1> [fps]   (temps global en secondes)"""
import sys, os, re, json
from playwright.sync_api import sync_playwright
NM, OUT, SHOT, T0, T1 = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
FPS = int(sys.argv[6]) if len(sys.argv) > 6 else 30
AMPS = json.load(open('amp.json')) if os.path.exists('amp.json') else []
os.makedirs(OUT, exist_ok=True)
CHAR_JS = re.search(r"CHAR_JS = r'''(.*?)'''", open('/home/claude/thenoise/tools/film3d.py').read(), re.S).group(1)
HTML = """<!doctype html><html><head><meta charset=utf-8><style>html,body{margin:0;background:#000;overflow:hidden}canvas{display:block}</style></head><body>
<script src="http://local/three.min.js"></script><script>""" + CHAR_JS + r"""</script><script>
const D=20.0;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(window.devicePixelRatio);R.setSize(540,960);document.body.prepend(R.domElement);
const scene=new THREE.Scene();
const sc=document.createElement('canvas');sc.width=4;sc.height=256;const sg=sc.getContext('2d');const gr=sg.createLinearGradient(0,0,0,256);
gr.addColorStop(0,'#3b3a6e');gr.addColorStop(.6,'#7a6aa8');gr.addColorStop(1,'#f3c98f');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
scene.add(new THREE.Mesh(new THREE.SphereGeometry(900,32,16),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),side:THREE.BackSide,fog:false})));
const camera=new THREE.PerspectiveCamera(60,540/960,.1,2000);scene.add(camera);
scene.add(new THREE.HemisphereLight(0xffffff,0x9a8a70,.95));
const sunL=new THREE.DirectionalLight(0xfff0d8,.6);sunL.position.set(-20,40,60);scene.add(sunL);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const B=(c,o)=>new THREE.MeshBasicMaterial({color:c,transparent:o!=null,opacity:o==null?1:o});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const lerp=(a,b,k)=>a+(b-a)*k;
const KEY=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1];if(t<=b[0]){const k=E((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k))}}return ks[ks.length-1].slice(1)};

// ---------- immeuble en coupe : étage du haut (chambre + clim), rez-de-chaussée, rue
const FY=6.9; // dessus du plancher du haut
box(60,.4,30,M(0xc9c5b8),-1.5,-.2,4);
box(60,.1,9,M(0x8a8a92),-1.5,0.02,9);
box(14,6.4,.5,M(0x8fb0d4),-4.5,3.2,-1.4);              // mur du bas
box(14,6.4,.5,M(0xF6D6A8),-4.5,10.1,-1.4);             // mur du haut (chambre)
for(let k=-6;k<=1;k++)box(.05,6.4,.02,M(0xe3c08a),k*1.6-.4,10.1,-1.12);
box(14,.5,6,M(0x8e8c96),-4.5,FY-.25,1.6);              // plancher
box(14,.5,6,M(0x8e8c96),-4.5,14.1,1.6);                // plafond
box(1,14.4,6,M(0x8e8c96),2.5,7.0,1.6);                 // mur extérieur droit
box(1,14.4,6,M(0x8e8c96),-11.5,7.0,1.6);               // mur gauche
box(2.6,3.2,.2,M(0x7ac0ff,0x7ac0ff,.35),-9,3.4,-1.05); // fenêtre du bas
box(2.6,3.2,.2,M(0x7ac0ff,0x7ac0ff,.35),-9,10.6,-1.05);// fenêtre du haut
box(1.8,3.6,.2,M(0x6b4a2f),-1.5,1.8,-1.05);            // porte du bas
// table + verre de thé glacé
box(2.4,.18,1.4,M(0x9a6a3a),-3.4,FY+1.25,1.8);
[[-4.4,-.8],[-2.4,-.8],[-4.4,.8],[-2.4,.8]].forEach(p=>box(.14,1.25,.14,M(0x7a5230),p[0]+1.0,FY+.62,1.8+p[1]));
const GLASS=new THREE.Group();GLASS.position.set(-3.4,FY+1.34,1.8);scene.add(GLASS);
const tea=new THREE.Mesh(new THREE.CylinderGeometry(.42,.34,1.1,20),M(0xc4701f,0x6a3600,.25));tea.position.y=.55;GLASS.add(tea);
const glassS=new THREE.Mesh(new THREE.CylinderGeometry(.46,.38,1.22,20),new THREE.MeshBasicMaterial({color:0xcfefff,transparent:true,opacity:.28}));glassS.position.y=.6;GLASS.add(glassS);
[[-.15,1.05,.05],[.12,1.1,-.08]].forEach(p=>box(.3,.3,.3,B(0xeaffff,.8),p[0],p[1],p[2],GLASS));
const SWEAT=[];for(let i=0;i<14;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.055,8,8),B(0xb8e6ff,0));const a=(i%7)/7*2.0-1.0;s.position.set(Math.sin(a)*.4,.2+((i*37)%10)/10*.8,Math.cos(a)*.4);s.userData={a:i*.07};GLASS.add(s);SWEAT.push(s)}
// climatiseur
const AC=new THREE.Group();AC.position.set(-6,FY+5.3,-.6);scene.add(AC);
box(5.2,1.6,1.2,M(0xf2f4f8),0,0,0,AC);box(5.2,.18,1.24,M(0xd6dbe4),0,-.55,0,AC);
const SLOT=box(4.4,.42,.14,M(0x1c2430),0,-.62,.62,AC);
const COIL=[];for(let i=0;i<11;i++){const b=box(.12,.34,.1,new THREE.MeshBasicMaterial({color:0x3aa0ff,transparent:true,opacity:0}),-2.0+i*.4,-.62,.7,AC);COIL.push(b)}
const LED=box(.18,.18,.1,new THREE.MeshBasicMaterial({color:0x44ff88}),2.2,.3,.62,AC);
// tuyau d'évacuation : du clim vers le mur extérieur puis dehors
const PY=FY+1.5;
box(.24,3.5,.24,M(0x9aa4b4),-3.9,PY+1.75+.0,-.5);box(7.6,.24,.24,M(0x9aa4b4),0.0,PY,-.5);
box(1.4,.24,.24,M(0x9aa4b4),3.7,PY,-.5);box(.24,.45,.24,M(0x9aa4b4),4.3,PY-.2,-.5);
const OUTX=4.3,OUTY=PY-.45;
const PUD=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.04,24),B(0x6fb6ff,.7));PUD.position.set(OUTX,.05,-.5);PUD.scale.set(.01,1,.01);scene.add(PUD);
// vapeur d'eau dans l'air (points) 
const DOTS=[];for(let i=0;i<30;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.17,10,10),B(0xcfeeff,.85));const bx=-10+((i*53)%100)/100*8.4, by=FY+1.3+((i*29)%100)/100*5.0, bz=-.2+((i*17)%100)/100*3.6;s.userData={bx,by,bz,i};scene.add(s);DOTS.push(s)}
const RING=new THREE.Mesh(new THREE.TorusGeometry(1,.06,8,32),B(0xFFC24B,0));RING.position.set(-4,FY+3.5,1.5);scene.add(RING);
// gouttes
const DROPS=[];for(let i=0;i<14;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.17,10,10),B(0x3aa0ff));d.scale.set(.8,1.3,.8);d.visible=false;scene.add(d);DROPS.push(d)}
const STARS=[];for(let i=0;i<4;i++){const s=new THREE.Mesh(new THREE.OctahedronGeometry(.35,0),B(0x9fd8ff));s.visible=false;scene.add(s);STARS.push(s)}
// coche verte
const CHK=new THREE.Group();CHK.position.set(6.6,5.8,1.2);scene.add(CHK);
const c1=box(.5,1.6,.3,B(0x35e07a),-.55,-.3,0,CHK);c1.rotation.z=.8;const c2=box(.5,2.8,.3,B(0x35e07a),.4,.2,0,CHK);c2.rotation.z=-.7;CHK.scale.setScalar(.001);
// personnages
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.3);
const NEI=mkChar({shirt:0x4a78e0,hair:0xbdbdbd,skin:0xe3b48e,ph:1.3});scene.add(NEI.g);NEI.g.scale.setScalar(1.3);
// temps des gouttes sortant du tuyau (tombent jusqu'au sol, la dernière sur la tête du voisin)
const DT=[7.7,8.4,9.1,12.9,13.4,13.9,14.4,15.0,15.7,16.3];
const HIT=16.92,FALLT=.62,HEAD=3.9;
const CAM=[
[0,   -3.6,10.2,13.5,  -3.6,9.8,0],
[1.5, -3.6,10.2,11.2,  -3.6,9.6,0],
[2.45,-5.0,11.6,8.6,   -5.4,11.4,0],
[4.0, -3.4,9.0,9.0,    -3.4,8.7,0],
[5.5, -5.6,11.2,9.4,   -5.8,11.0,0],
[7.4, -1.5,10.4,13.0,  -1.5,10.0,0],
[9.0, 1.5,8.0,13.5,    1.5,7.4,0],
[9.8, -4.0,11.4,10.5,  -4.0,10.8,0],
[12.0,-4.4,11.6,8.8,   -4.4,11.2,0],
[13.0, 2.4,6.2,15.5,   2.4,6.0,0],
[14.4, 4.6,4.8,10.8,   4.4,4.2,0],
[16.0, 4.6,5.2,9.4,    4.4,4.4,0],
[16.9, 3.6,5.8,13.5,   3.4,5.5,0],
[18.0, -0.5,8.0,17.5,  -0.5,7.5,0],
[D,   -0.5,7.6,19.5,  -0.5,7.4,0]];
const clamp01=k=>Math.max(0,Math.min(1,k));
window.F=function(o){const tg=o.tg,am=o.amp||0;
 // narrateur
 NARR.g.position.set(-1.0,FY,2.2);NARR.g.rotation.y=-.15;NARR.y0=FY;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 const up=E((tg-9.2)/.2)*(1-E((tg-10.5)/.25));         // bras en l'air à « והפתעה »
 if(up>.01){NARR.aL.rotation.x=lerp(NARR.aL.rotation.x,-2.7,up);NARR.aR.rotation.x=lerp(NARR.aR.rotation.x,-2.7,up)}
 const th=E((tg-14.2)/.2)*(1-E((tg-15.0)/.25));        // pouce levé « זה רגיל »
 if(th>.01){NARR.aR.rotation.x=lerp(NARR.aR.rotation.x,-2.2,th);NARR.aR.rotation.z=lerp(NARR.aR.rotation.z,-.3,th)}
 const wv=E((tg-17.4)/.2);                              // salut final
 if(wv>.01){NARR.aR.rotation.x=lerp(NARR.aR.rotation.x,-2.5,wv);NARR.aR.rotation.z=lerp(NARR.aR.rotation.z,-.4+Math.sin(tg*12)*.5,wv)}
 // voisin du rez-de-chaussée : arrive sous le tuyau, reçoit la goutte
 const nx=lerp(7.2,OUTX,E((tg-14.7)/.9));
 NEI.g.position.set(nx,0,-.2);NEI.g.rotation.y=-.1;NEI.y0=0;animChar(NEI,tg,0,'talk');
 const look=E((tg-15.7)/.25);const hit=tg>=HIT?E((tg-HIT)/.12)*(1-E((tg-HIT-1.6)/.4)*0):0;
 NEI.head.rotation.x=-.5*look*(tg<HIT?1:0)-.05;
 if(tg>=HIT){NEI.aL.rotation.x=lerp(NEI.aL.rotation.x,-2.4,hit);NEI.aR.rotation.x=lerp(NEI.aR.rotation.x,-2.4,hit);NEI.mo.scale.y=lerp(NEI.mo.scale.y,3.2,hit);NEI.g.position.x=nx+Math.sin(tg*40)*.05*Math.exp(-(tg-HIT)*4)}
 // clim : serpentin froid qui s'allume, clim qui se serre à « סוחט »
 const cold=E((tg-2.55)/.5);COIL.forEach((b,i)=>{b.material.opacity=cold*(.55+.45*Math.sin(tg*5+i))});
 const sq=Math.max(0,Math.sin(clamp01((tg-12.05)/.6)*Math.PI));AC.scale.set(1-.08*sq,1+.12*sq,1);
 // thé glacé : la buée se forme
 const sw=E((tg-4.3)/1.0);SWEAT.forEach((s,i)=>{s.material.opacity=sw*.9;s.position.y=.2+((i*37)%10)/10*.8-sw*(tg>5.0?(tg-5.0)*.12:0)*(i%3==0?1:0)});
 glassS.material.opacity=.28+.25*sw;
 // vapeur : flotte, puis est aspirée par le clim
 const inW=(tg>=5.5&&tg<8.0), inW2=(tg>=10.0&&tg<12.9);
 DOTS.forEach(s=>{const u=s.userData,i=u.i;let x=u.bx+Math.sin(tg*1.1+i)*.35,y=u.by+Math.cos(tg*1.3+i*2)*.3,z=u.bz,al=.85,sc=1;
  const w=inW?[5.5+((i*7)%10)*.05,.85]:inW2?[10.0+((i*7)%10)*.1,.9]:null;
  if(w){const q=clamp01((tg-w[0])/w[1]);const e=E(q);x=lerp(x,-6+(i%5-2)*.8,e);y=lerp(y,FY+4.7,e);z=lerp(z,.3,e);sc=1-.7*e;al=.85*(1-Math.pow(q,3))}
  else if(tg>=8.0&&tg<8.6){al=.85*E((tg-8.0)/.6)}else if(tg>=12.9&&tg<13.5){al=.85*E((tg-12.9)/.6)}
  s.position.set(x,y,z);s.scale.setScalar(sc);s.material.opacity=Math.max(0,al);s.visible=al>.02});
 // anneau jaune qui entoure l'air à « באוויר של החדר »
 const rg=E((tg-10.3)/.2)*(1-E((tg-12.0)/.3));RING.visible=rg>.02;RING.material.opacity=.9*rg;RING.scale.set(2.6,2.6,1);RING.rotation.x=0;RING.position.set(-5.6,FY+3.2,1.6);
 // gouttes : tombent du tuyau
 let hitS=false,ground=0;DROPS.forEach((d,k)=>{const t0=DT[k];if(t0==null){d.visible=false;return}const q=(tg-t0)/FALLT;
  if(q<0||q>1){d.visible=false;if(q>1&&k<DT.length-1)ground++;return}
  d.visible=true;const f=q*q;const endY=(k==DT.length-1)?HEAD:.3;d.position.set(OUTX,OUTY-(OUTY-endY)*f,-.5)});
 const gr=DT.slice(0,-1).filter(t=>tg>t+FALLT).length;PUD.scale.set(.1+.16*gr,1,.1+.16*gr);
 // éclaboussure sur le voisin
 STARS.forEach((s,i)=>{const d=tg-HIT;const v=(d>=0&&d<.5)?1-d/.5:0;s.visible=v>.05;if(s.visible){s.position.set(OUTX+(i-1.5)*.55,HEAD+.1+d*2,-.3);s.scale.setScalar(v*.9+.1);s.rotation.z=i+tg*6}});
 if(tg>=HIT){NEI.g.position.x=nx+Math.sin(tg*40)*.05*Math.exp(-(tg-HIT)*4);NEI.aL.rotation.x=-2.4;NEI.aR.rotation.x=-2.4;NEI.mo.scale.y=3.2}
 // coche verte
 const ck=E((tg-14.25)/.2)*(1-E((tg-15.2)/.2));CHK.scale.setScalar(.001+ck*.5);
 const c=KEY(tg,CAM);camera.position.set(c[0],c[1],c[2]);camera.lookAt(c[3],c[4],c[5]);R.render(scene,camera)};
window.ready=true;
</script></body></html>"""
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
