"""השכנים 01.12 : « למה אין קומה 13 ? » : panneau de boutons sans 13, immeuble en coupe (étage 13 réel étiqueté 14), grille de 74 immeubles (10 en or = 13,5 %).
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
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(window.devicePixelRatio);R.setSize(540,960);document.body.prepend(R.domElement);
const scene=new THREE.Scene();
const sc=document.createElement('canvas');sc.width=4;sc.height=256;const sg=sc.getContext('2d');const gr=sg.createLinearGradient(0,0,0,256);
gr.addColorStop(0,'#1d2a6e');gr.addColorStop(.5,'#5a52a8');gr.addColorStop(.85,'#e8789c');gr.addColorStop(1,'#ffc08a');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
scene.add(new THREE.Mesh(new THREE.SphereGeometry(900,32,16),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),side:THREE.BackSide,fog:false})));
scene.fog=new THREE.Fog(0x6a58a8,140,620);
const camera=new THREE.PerspectiveCamera(60,540/960,.1,2000);
scene.add(new THREE.HemisphereLight(0xffffff,0x6a5a80,.7));const sun=new THREE.DirectionalLight(0xfff0d8,.8);sun.position.set(-30,60,80);scene.add(sun);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};

const FH=3.2,W=12,DP=8,NF=15;
const WALLS=[0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A,0xE2CCFF,0xFFD0A8,0xFFE08A,0xBFE3FF,0xFFC7D9,0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A];
function tex(txt,w,h,bg,fg,fs){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');if(bg){g.fillStyle=bg;g.fillRect(0,0,w,h)}g.fillStyle=fg;g.font='900 '+fs+'px Heebo, Arial, sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,w/2,h/2+4);const t=new THREE.CanvasTexture(c);return t}
const plane=(w,h,t,x,y,z,tr)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:1,depthWrite:false}));m.position.set(x,y,z);scene.add(m);return m};
// ---------- immeuble en coupe
const BX=0;
const labels=[],badges=[];
for(let f=0;f<NF;f++){const y=f*FH;const g=new THREE.Group();g.position.set(BX,y,0);scene.add(g);
  box(W+.6,.3,DP+.4,M(0xa59ec8),0,.15,0,g);
  box(W,FH-.3,.3,M(WALLS[f]),0,.3+(FH-.3)/2,-DP/2,g);
  box(.3,FH-.3,DP,M(0x8d86a8),-W/2,.3+(FH-.3)/2,0,g);box(.3,FH-.3,DP,M(0x8d86a8),W/2,.3+(FH-.3)/2,0,g);
  // fenêtre
  box(2.6,1.3,.1,M(0xcfeaff,0x6aa0d0,.5),-2.6,1.7,-DP/2+.2,g);box(2.6,1.3,.1,M(0xcfeaff,0x6aa0d0,.5),2.6,1.7,-DP/2+.2,g);
  const L=new THREE.PointLight(0xfff0c8,.12,10,2);L.position.set(f%2?-3:3,FH-.6,2);g.add(L);
  const num=f+1;const lab=num<=12?String(num):String(num+1);
  const real=(num===13);
  const t=tex(lab,128,128,real?'#FFC24B':'#2a2550',real?'#140c04':'#ffffff',96);
  const pl=plane(1.5,1.5,t,BX-W/2-1.2,y+1.2,DP/2+.1);labels.push(pl)}
box(W+1,.4,DP+1,M(0x3a3660),BX,NF*FH+.2,0);
// fantôme « 13 » à côté de la vraie étage 13 (index 12)
const ghost=plane(2.6,2.6,tex('13',256,256,null,'#FFC24B',200),BX-W/2-3.4,12*FH+1.3,DP/2+.2);ghost.material.opacity=0;
const ring=new THREE.Mesh(new THREE.BoxGeometry(W+1.2,FH+.2,.2),new THREE.MeshBasicMaterial({color:0xFFC24B,transparent:true,opacity:0}));ring.position.set(BX,12*FH+FH/2,DP/2+.15);scene.add(ring);
// cabine qui monte dans le puits (à droite)
const car=new THREE.Group();scene.add(car);const CW=1.2,CH=2.7;
box(2*CW,CH,.15,M(0xf0e4c4),0,CH/2,-1.25,car);box(.15,CH,2.6,M(0xe8dcb8),-CW,CH/2,0,car);box(.15,CH,2.6,M(0xe8dcb8),CW,CH/2,0,car);box(2*CW+.2,.2,2.6,M(0xc0b898),0,CH,0,car);box(2*CW+.2,.2,2.6,M(0xdad2b8),0,.1,0,car);
box(2*CW+.2,.35,.15,M(0xFFC24B,0xb07800,.7),0,CH-.25,1.3,car);
const pax=[];[[-.5,0xE5484D],[.5,0x2fbf71]].forEach((a,i)=>{const c=mkChar({shirt:a[1],hair:[0x2a160c,0x111111][i],long:i==1,skin:[0xf1c7a2,0xe8b48a][i],ph:i*.9});c.g.scale.setScalar(.72);c.g.position.set(a[0],.25,-.2);car.add(c.g);pax.push(c)});
// ---------- panneau de boutons (zone à part)
const PX=-300;
box(60,.2,60,M(0x2f2a4a),PX,-6,0);
box(5.2,12.6,.6,M(0x6c7388,0x20263a,.3),PX,0,-.3);box(4.4,11.8,.2,M(0x23283a),PX,0,.05);
box(14,14,.2,M(0x3a3660),PX,0,-1.2);
const btnNames=['10','11','12',null,'14','15'];const btn=[];
btnNames.forEach((n,i)=>{const y=-4.2+i*1.7;if(n){const b=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.35,32),M(0x9aa3bd,0x000000,0));b.rotation.x=Math.PI/2;b.position.set(PX,y,.3);scene.add(b);
  const t=tex(n,128,128,null,'#10131c',84);plane(.95,.95,t,PX,y,.52);btn.push({b,n,y})}});
const gapY=-4.2+3*1.7;const gapT=tex('?',160,160,null,'#FFC24B',150);const gapQ=plane(1.5,1.5,gapT,PX,gapY,.55);
const gapG=new THREE.Mesh(new THREE.CylinderGeometry(.6,.6,.1,32),M(0x0c0e16));gapG.rotation.x=Math.PI/2;gapG.position.set(PX,gapY,.2);scene.add(gapG);
// ---------- grille de 74 immeubles (zone à part)
const GX=300,GZ=0;const tiles=[];const HI=new Set([3,11,18,24,31,39,46,53,61,68]);
for(let i=0;i<74;i++){const r=Math.floor(i/10),c=i%10;const h=3+((i*37)%7)*.6;
  const m=new THREE.MeshStandardMaterial({color:0x4a5aa8,emissive:0x1a2250,emissiveIntensity:.6,roughness:.8});
  const b=box(1.5,h,1.5,m,GX+(c-4.5)*2.2,h/2,GZ+(r-3.5)*2.2);tiles.push({b,m,i,h,hi:HI.has(i)})}
box(40,.2,40,M(0x2f2a4a),GX,-.1,GZ);
box(4.5,.35,3.2,M(0xFFC24B),-3.5,12*FH+.1,5.6);box(4.5,.9,.15,M(0xe9b044),-3.5,12*FH+.65,7.1);
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const TS=[7.0,10.5,13.0]; // 7.0 = grille, 10.5 = 13,5 %, 13.0 = fin
function carY(t){const e=E(t/4.4);return .3+ (11*FH-.3)*e*0 + (e*(12*FH+0))*(t<4.4?1:0)+(t>=4.4?12*FH:0)}
window.F=function(o){const tg=o.tg,am=o.amp||0;
 // cabine: monte pendant a (0 -> 4.4), reste à l'étage 13 réel, redescend un peu en d
 let cy; if(tg<4.4)cy=.3+E(tg/4.4)*(11*FH); else if(tg<13)cy=.3+11*FH+E((tg-4.4)/1.2)*FH; else cy=.3+12*FH-E((tg-13)/3)*4*FH;
 car.position.set(W/2-2.0,cy,-DP/2+2.6);pax.forEach((c,i)=>animChar(c,tg,0,'talk'));
 // fantôme 13 + anneau
 const gk=E((tg-5.2)/.6);ghost.material.opacity=tg>=5.2&&tg<13?gk:Math.max(0,1-(tg-13)*2);ring.material.opacity=(tg>=5.4&&tg<13)?.25+.25*Math.sin(tg*6):0;
 gapQ.material.opacity=tg<3.9?(.7+.3*Math.sin(tg*8)):0;gapQ.scale.setScalar(1+.12*Math.sin(tg*8));
 btn.forEach(b=>{const on=(b.n==='12'&&tg>3.1&&tg<3.9)||(b.n==='14'&&tg>=3.9&&tg<5);b.b.material.color.set(on?0xFFC24B:0x9aa3bd);b.b.material.emissive.set(on?0xff9a00:0x000000);b.b.material.emissiveIntensity=on?1.2:0});
 // grille : 10 immeubles dorés s'allument de 10.5 à 12.9
 let hiN=0;tiles.forEach(t=>{if(t.hi){const k=(tg-10.5-hiN*.22);hiN++;const on=k>0;t.m.color.set(on?0xFFC24B:0x4a5aa8);t.m.emissive.set(on?0xffa000:0x1a2250);t.m.emissiveIntensity=on?(.9+.4*Math.sin(tg*8)):.6;t.b.scale.y=on?1+.35*E(k/.3):1;t.b.position.y=t.h*t.b.scale.y/2}});
 // narrateur + caméra
 let np,ns=1.35,nrot=0,cam,look;
 if(tg<4.4){const k=tg/4.4;cam=[PX-1.5+1.8*E(k),gapY-1.2+1.6*E(k),13.5-3.0*E(k)];look=[PX,gapY-.2+.2*E(k),0];np=[PX-3.0,gapY-3.9,4.0];nrot=.35;ns=1.0}
 else if(tg<7.0){const k=(tg-4.4)/2.6;cam=[-3+2*E(k),12*FH+4,37-4*E(k)];look=[-2.5,12*FH+1.8,0];np=[-3.5,12*FH+.3,5.6];nrot=.35;ns=1.5}
 else if(tg<13.0){const k=(tg-7.0)/6.0;cam=[GX-8+16*k,19-3*E(k),GZ+33-5*k];look=[GX,3.0,GZ];np=[GX-6+2*E(k),0,GZ+19];nrot=.6;ns=2.4}
 else{const k=(tg-13)/5;cam=[-3+3*E(k),12*FH+4+10*E(k),24+20*E(k)];look=[0,12*FH+1.5-2*E(k),0];np=[-3.5,12*FH+.3,5.6];nrot=.35;ns=1.5}
 NARR.g.position.set(...np);NARR.g.scale.setScalar(ns);NARR.g.rotation.y=nrot;NARR.y0=np[1];animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 camera.position.set(...cam);camera.lookAt(...look);R.render(scene,camera)};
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
    if os.environ.get('ONLY'):
        frames = [int(x) for x in os.environ['ONLY'].split(',')]
    else:
        frames = range(i0, i1)
    for i in frames:
        tg = i / FPS
        pg.evaluate('o=>F(o)', {'shot': SHOT, 'tg': tg, 'amp': AMPS[min(len(AMPS) - 1, i)] if AMPS else 0})
        pg.screenshot(path=f'{OUT}/f{i - i0:04d}.jpg', type='jpeg', quality=90, timeout=240000)
    print(SHOT, 'images', len(list(frames)), 'erreurs', errs[:5]); b.close()
