"""השכנים 02.12 : « למה האור בחדר המדרגות נכבה לבד ? » : cage d'escalier en coupe (5 étages), bouton mural + minuteur, facture, compteur partagé, lumières qui s'éteignent.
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
gr.addColorStop(0,'#1d2a6e');gr.addColorStop(.5,'#4a4590');gr.addColorStop(.85,'#a8588a');gr.addColorStop(1,'#e8a07a');sg.fillStyle=gr;sg.fillRect(0,0,4,256);
scene.add(new THREE.Mesh(new THREE.SphereGeometry(900,32,16),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc),side:THREE.BackSide,fog:false})));
const camera=new THREE.PerspectiveCamera(60,540/960,.1,2000);scene.add(camera);
const hemi=new THREE.HemisphereLight(0xffffff,0x6a5a80,.5);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,.35);sun.position.set(-30,60,80);scene.add(sun);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const B=(c)=>new THREE.MeshBasicMaterial({color:c});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};
const FH=3.4,W=10,DP=7,NF=5,BZ=-DP/2;
const WALLS=[0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A];
const DOORS=[0xC9784A,0x4A7DC9,0xC94A7D,0x4AC98A,0xC9A24A];
const lamps=[],btns=[],glows=[];
for(let f=0;f<NF;f++){const y=f*FH;const g=new THREE.Group();g.position.set(0,y,0);scene.add(g);
  box(W+.6,.3,DP+.4,M(0xa59ec8),0,.15,0,g);
  box(W,FH-.3,.3,M(WALLS[f],WALLS[f],.04),0,.3+(FH-.3)/2,BZ,g);
  box(.3,FH-.3,DP,M(0x8d86a8),-W/2,.3+(FH-.3)/2,0,g);box(.3,FH-.3,DP,M(0x8d86a8),W/2,.3+(FH-.3)/2,0,g);
  // porte d'appartement
  box(1.8,2.7,.14,M(DOORS[f],DOORS[f],.15),2.2,.3+1.35,BZ+.22,g);box(.18,.18,.08,M(0xffe9a8,0xffc24b,.8),2.75,1.5,BZ+.34,g);
  const dg=new THREE.Mesh(new THREE.PlaneGeometry(2.4,3.3),new THREE.MeshBasicMaterial({color:0xFFC24B,transparent:true,opacity:0,depthWrite:false}));dg.position.set(2.2,.3+1.5,BZ+.4);g.add(dg);glows.push(dg);
  // bouton mural
  box(.55,.8,.1,M(0x2a2a3a),-.8,1.7,BZ+.2,g);
  const bt=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.12,24),new THREE.MeshStandardMaterial({color:0xff8a00,emissive:0xff6a00,emissiveIntensity:.3}));bt.rotation.x=Math.PI/2;bt.position.set(-.8,1.7,BZ+.3);g.add(bt);btns.push(bt);
  // lampe de plafond
  box(.12,.5,.12,M(0x333344),.6,FH-.55,0.4,g);
  const bulb=new THREE.Mesh(new THREE.SphereGeometry(.3,20,14),new THREE.MeshStandardMaterial({color:0xfff2c8,emissive:0xffe08a,emissiveIntensity:0}));bulb.position.set(.6,FH-.95,0.4);g.add(bulb);
  const L=new THREE.PointLight(0xffecb8,0,13,1.6);L.position.set(.6,FH-1.1,1.2);g.add(L);lamps.push({bulb,L});
  // escalier
  if(f<NF-1){for(let i=0;i<6;i++){const h=(i+1)*(FH-.3)/6;box(.3,h,1.6,M(0x6a6388),-4.6+i*.3,.3+h/2,-2.5,g)}}
}
box(W+1,.4,DP+.6,M(0x3a3660),0,NF*FH+.2,0);
// compteur partagé + fils
const meter=new THREE.Group();meter.position.set(4.1,.3+1.5,BZ+.45);scene.add(meter);
box(1.3,1.7,.35,M(0x9aa0b4),0,0,0,meter);box(1.0,1.0,.1,M(0x1a1d2b),0,.15,.2,meter);
const dial=new THREE.Mesh(new THREE.CircleGeometry(.4,32),B(0xfff6d8));dial.position.set(0,.15,.27);meter.add(dial);
const hand=box(.06,.34,.02,B(0xd02020),0,.15,.3,meter);hand.geometry.translate(0,.15,0);
const bolt=(()=>{const s=new THREE.Shape();s.moveTo(.3,1);s.lineTo(-.5,-.1);s.lineTo(-.05,-.1);s.lineTo(-.3,-1);s.lineTo(.5,.15);s.lineTo(.05,.15);s.closePath();return s})();
const bm=new THREE.Mesh(new THREE.ExtrudeGeometry(bolt,{depth:.04,bevelEnabled:false}),B(0xFFC24B));bm.scale.set(.2,.2,1);bm.position.set(0,-.55,.22);meter.add(bm);
const WX=4.75;
box(.16,NF*FH-1,.12,B(0xffb020),WX,.8+(NF*FH-1)/2,BZ+.2);
for(let f=0;f<NF;f++){box(WX-2.2,.1,.1,B(0xffb020),(WX+2.2)/2,f*FH+3.0,BZ+.2)}
const pulses=[];for(let i=0;i<6;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.2,12,10),B(0xfff6c0));p.position.set(WX,0,BZ+.35);scene.add(p);pulses.push(p)}
// facture (collée à la caméra)
const bill=new THREE.Group();camera.add(bill);bill.position.set(0,0,-7);bill.visible=false;
box(3.2,4.2,.06,B(0xfaf3dc),0,0,0,bill);box(3.2,.5,.07,B(0xFFC24B),0,1.85,.01,bill);
for(let i=0;i<5;i++){box(2.4-(i%2)*.5,.16,.07,B(0x4a4660),(i%2)*-.12,.75-i*.42,.02,bill)}
const bb=new THREE.Mesh(new THREE.ExtrudeGeometry(bolt,{depth:.04,bevelEnabled:false}),B(0xe08a00));bb.scale.set(.5,.5,1);bb.position.set(0,-1.35,.05);bill.add(bb);
// minuteur circulaire sur le mur (étage 0)
const ringMat=new THREE.MeshBasicMaterial({color:0xFFC24B,side:THREE.DoubleSide});const ring=new THREE.Mesh(new THREE.RingGeometry(.95,1.22,64,1,Math.PI/2,Math.PI*2),ringMat);ring.position.set(-.8,1.7,BZ+.45);ring.visible=false;scene.add(ring);
const ringBg=new THREE.Mesh(new THREE.RingGeometry(.95,1.22,64),new THREE.MeshBasicMaterial({color:0x2a2550,transparent:true,opacity:.6,side:THREE.DoubleSide}));ringBg.position.set(-.8,1.7,BZ+.44);ringBg.visible=false;scene.add(ringBg);
// personnages
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.1);NARR.g.position.set(-2.1,.3,-1.4);NARR.g.rotation.y=.3;
const C2=mkChar({shirt:0xE5484D,hair:0x111111,long:true,skin:0xe8b48a,ph:1.3});scene.add(C2.g);C2.g.scale.setScalar(.88);C2.g.position.set(2.2,FH+.3,-2.6);C2.g.visible=false;C2.y0=FH+.3;
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const lerp=(a,b,k)=>a+(b-a)*k;
const KEY=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1];if(t<=b[0]){const k=E((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k))}}return ks[ks.length-1].slice(1)};
// caméra : [t, cx,cy,cz, lx,ly,lz]
const CAM=[[0,-.4,3.4,11.5,-1,3.5,-3],[2.4,-1.0,3.2,8.6,-1.2,3.2,-3],[3.6,-1.3,3.0,6.6,-1.0,3.1,-3],[5.1,-1.2,2.9,5.8,-1.0,3.0,-3],[5.9,0,3.0,10,0,2.6,0],[6.9,.4,3.6,13,0,3.2,0],[9.8,.8,11.0,19,0,10.4,0],[11.0,0,4.6,13.5,0,4.4,0],[11.4,-.6,3.0,8.2,-1.0,3.1,-3],[14.2,-1.2,2.9,5.8,-1.0,3.0,-3],[16.8,0,8.2,21,0,7.6,0]];
window.F=function(o){const tg=o.tg,am=o.amp||0;
 // lampes : allumées 2.85-5.1 puis 6.9-15.3 (éteintes en cascade de haut en bas 15.2-16.4)
 for(let f=0;f<NF;f++){let on=0;
  if(tg>=2.85&&tg<5.05)on=1;
  if(tg>=4.7&&tg<5.1&&Math.sin(tg*55)>0.2)on=0.35;
  if(tg>=6.9){on=1;const off0=15.2+(NF-1-f)*.28;if(tg>=off0)on=Math.max(0,1-(tg-off0)*6)}
  const fl=(tg>=2.85&&tg<3.0)?1.5:1;
  const l=lamps[f];l.L.intensity=on*.5*fl;l.bulb.material.emissiveIntensity=on*1.6;
  btns[f].material.emissiveIntensity=on?1.4:.3}
 hemi.intensity=.42+(tg>=2.85&&tg<5.05?.08:0)+(tg>=6.9&&tg<15.2?.08:0);
 // bouton enfoncé
 const press=tg>2.35&&tg<2.85?Math.sin((tg-2.35)/.5*Math.PI):0;btns[0].position.z=BZ+.3-press*.07;
 // minuteur
 const rk=(tg-3.7)/1.35;ring.visible=ringBg.visible=tg>=3.6&&tg<5.1;
 if(ring.visible){const th=Math.max(.02,Math.PI*2*(1-Math.max(0,rk)));ring.geometry.dispose();ring.geometry=new THREE.RingGeometry(.95,1.22,64,1,Math.PI/2,th)}
 // facture
 const bk=tg-5.15;bill.visible=bk>0&&tg<6.95;if(bill.visible){const s=bk<.35?E(bk/.35)*1.12:(tg>6.55?1.12*Math.max(0,1-(tg-6.55)/.4):1.12-.12*E((bk-.35)/.25))+(bk>.6?.03*Math.sin(tg*9):0);bill.scale.setScalar(Math.max(.01,s));bill.rotation.z=.1*Math.sin(tg*3);bill.rotation.y=.25*Math.sin(tg*2.2)}
 // compteur + impulsions
 hand.rotation.z=-tg*3.2;const pf=(tg>=6.9&&tg<15.2);
 pulses.forEach((p,i)=>{p.visible=pf;const k=((tg*.55+i/6)%1);p.position.y=.8+k*(NF*FH-1)});
 // portes dorées « pour tous » 9.15–9.76 puis restent
 glows.forEach((g,f)=>{const k=(tg-(9.0+f*.14));g.material.opacity=tg>=9.0&&tg<15.2?Math.min(.45,k*1.5)*(.8+.2*Math.sin(tg*6+f)):0});
 // narrateur : parle, appuie sur le bouton (bras à droite) ; geste de haussement ensuite
 NARR.y0=.3;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 if(tg>2.2&&tg<3.2){const k=E((tg-2.2)/.3)*(1-E((tg-2.95)/.25));NARR.aR.rotation.z=-(.12+1.25*k);NARR.aR.rotation.x=-.2-.6*k}
 if(tg>12.3&&tg<14.2){const k=E((tg-12.3)/.3);NARR.aR.rotation.z=-(.12+1.2*k);NARR.aR.rotation.x=-.2-.5*k}
 // personnage 2 : sort de sa porte (étage 1), traverse le palier sans éteindre
 C2.g.visible=tg>=9.8&&tg<15.5;if(C2.g.visible){const k=E((tg-9.8)/1.6);C2.g.position.set(lerp(2.2,-.4,k),FH+.3+Math.abs(Math.sin(tg*8))*.06*(k<1?1:0),-1.4);C2.g.rotation.y=-.5*(k<1?1:0);animChar(C2,tg,0,'talk')}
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
