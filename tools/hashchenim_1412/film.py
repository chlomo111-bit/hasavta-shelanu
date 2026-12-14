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
const D=16.0;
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

// ---------- façade d'immeuble : porte d'entrée + ferme-porte en coupe (agrandi)
box(60,.4,30,M(0xc9c5b8),-1.5,-.2,4);
box(60,.1,9,M(0x8a8a92),-1.5,0.02,9);
const WALL=M(0xF6D6A8);
box(6.6,14,.8,WALL,-4.9,7,-1.7);box(6.6,14,.8,WALL,4.9,7,-1.7);box(3.2,9,.8,WALL,0,9.5,-1.7);
box(3.2,5,.6,M(0x2a2230),0,2.5,-2.3);                       // hall sombre
box(.25,5.1,.9,M(0x6b4a2f),-1.62,2.55,-1.3);box(.25,5.1,.9,M(0x6b4a2f),1.62,2.55,-1.3);box(3.5,.25,.9,M(0x6b4a2f),0,5.1,-1.3);
[[-6.2,8.0],[-3.6,8.0],[3.6,8.0],[6.2,8.0],[-6.2,3.2],[6.2,3.2]].forEach(p=>box(1.5,1.7,.2,M(0x7ac0ff,0x7ac0ff,.35),p[0],p[1],-1.25));
const PIV=new THREE.Group();PIV.position.set(-1.5,0,-1.2);scene.add(PIV);
box(3,5,.25,M(0x4a78a8),1.5,2.5,0,PIV);box(1.9,2.4,.28,M(0x9fd0f0,0x9fd0f0,.25),1.5,3.2,0,PIV);box(.14,.7,.2,M(0xFFC24B,0xFFC24B,.3),2.7,2.4,.2,PIV);
// ferme-porte en coupe (agrandi) au-dessus de la porte
const HX=0,HY=6.9,HZ=.3;
box(6.4,1.9,1.3,new THREE.MeshBasicMaterial({color:0x9aa4b4,transparent:true,opacity:.30}),HX,HY,HZ-.05);
box(6.6,.14,1.4,M(0x6c7686),HX,HY+.98,HZ-.05);box(6.6,.14,1.4,M(0x6c7686),HX,HY-.98,HZ-.05);
box(.3,1.8,1.2,M(0x6c7686),-3.2,HY,HZ-.05);
const OIL=box(5.7,.55,.9,new THREE.MeshBasicMaterial({color:0x3aa0ff,transparent:true,opacity:.55}),HX+.05,HY-.5,HZ-.1);
const SPR=[];for(let i=0;i<12;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(.45,.07,8,20),M(0xFFC24B,0xFFAA00,.5));r.rotation.y=Math.PI/2;r.position.set(-2.9,HY+.3,HZ);scene.add(r);SPR.push(r)}
const PLATE=box(.18,1.3,.9,M(0xdadde4),0,HY+.3,HZ);
const ODOTS=[];for(let i=0;i<14;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.09,8,8),B(0xcfeeff,.9));scene.add(d);ODOTS.push(d)}
const ARR=new THREE.Group();ARR.position.set(-4.4,HY+.3,HZ+.2);scene.add(ARR);
box(1.0,.3,.2,B(0xFFC24B),-.2,0,0,ARR);const ah=new THREE.Mesh(new THREE.ConeGeometry(.36,.6,3),B(0xFFC24B));ah.rotation.z=-Math.PI/2;ah.position.set(.55,0,0);ARR.add(ah);ARR.scale.setScalar(.001);
const GLOW=new THREE.Mesh(new THREE.SphereGeometry(1.3,16,16),B(0xFFC24B,0));GLOW.scale.set(2.2,.9,.9);GLOW.position.set(-1.2,HY+.3,HZ);scene.add(GLOW);
const SW=[];for(let i=0;i<3;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.12,8,8),B(0xb8e6ff,0));scene.add(s);SW.push(s)}
// personnages
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.3);
const NEI=mkChar({shirt:0x4a78e0,hair:0xbdbdbd,skin:0xe3b48e,ph:1.3});scene.add(NEI.g);NEI.g.scale.setScalar(1.3);
const CAM=[
[0,   0,4.3,15.5,   0,4.0,0],
[1.5, -.3,4.2,12.5, -.3,4.0,0],
[2.5, 0,4.2,11.8,   0,4.0,0],
[4.7, .5,4.3,11.3,  .5,4.0,0],
[6.4, 0,4.2,12,     0,4.0,0],
[7.0, -.8,4.2,11.5, -.8,4.0,0],
[8.7, 0,4.2,11.4,   0,4.0,0],
[9.6, 0,4.3,11.0,   0,4.0,0],
[11.0,-.6,4.2,12,   -.6,4.0,0],
[12.1,.6,4.2,11,    .4,4.0,0],
[13.8,0,4.2,13.5,   0,4.0,0],
[D,   0,4.3,16.5,   0,4.0,0]];
const clamp01=k=>Math.max(0,Math.min(1,k));
// compression c(t) : 0 = ressort détendu (porte fermée), 1 = comprimé (porte ouverte)
const CC=[[0,.34],[1.6,.26],[4.7,.12],[6.2,.07],[6.9,.07],[8.6,1.0],[9.3,.98],[11.0,.72],[13.7,.68],[D,.14]];
const cOf=t=>{for(let i=0;i<CC.length-1;i++){const a=CC[i],b=CC[i+1];if(t<=b[0]){const k=(t-a[0])/(b[0]-a[0]);const e=(i==4)?E(k):k;return lerp(a[1],b[1],e)}}return CC[CC.length-1][1]};
window.F=function(o){const tg=o.tg,am=o.amp||0;
 const c=cOf(tg);
 PIV.rotation.y=-c*1.3;
 // ressort : anneaux serrés selon c
 const sp=lerp(.5,.2,c),x0=-2.9;SPR.forEach((r,i)=>{r.position.x=x0+i*sp;r.position.y=HY+.3});
 PLATE.position.x=x0+11*sp+.35;
 GLOW.material.opacity=.14*(c>.5?(c-.5)*2:0)+.05*Math.sin(tg*6)*(tg>1.7&&tg<4.7?1:0);
 SPR.forEach(r=>r.material.emissiveIntensity=.35+.9*c);
 // gouttes d'huile : coulent doucement (phase huile 4.7–6.4 et fermeture 9.3–13)
 const oilOn=(tg>4.6&&tg<6.5)||(tg>9.3&&tg<13.8)||(tg<1.7);
 ODOTS.forEach((d,i)=>{const ph=((i/14)+tg*(oilOn?.16:.03))%1;d.position.set(-2.8+ph*5.4,HY-.5+Math.sin(i*2+tg*2)*.14,HZ-.1+((i%3)-1)*.18);d.material.opacity=oilOn?.95:.3});
 OIL.material.opacity=.4+(oilOn?.25:0)*(.6+.4*Math.sin(tg*4));
 // flèche « הכוח שלכם » : pousse dans le ressort
 const ar=E((tg-9.3)/.2)*(1-E((tg-11.0)/.3));ARR.scale.setScalar(.001+ar*1.0);ARR.position.x=-4.4+Math.sin(tg*8)*.12;
 // narrateur : à gauche devant la façade
 NARR.g.position.set(-3.3,0,3.0);NARR.g.rotation.y=.3;NARR.y0=0;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 const up=E((tg-6.5)/.2)*(1-E((tg-9.4)/.3));
 if(up>.01){NARR.aL.rotation.x=lerp(NARR.aL.rotation.x,-2.7,up);NARR.aR.rotation.x=lerp(NARR.aR.rotation.x,-2.7,up)}
 const wv=E((tg-13.9)/.2);
 if(wv>.01){NARR.aR.rotation.x=lerp(NARR.aR.rotation.x,-2.5,wv);NARR.aR.rotation.z=lerp(NARR.aR.rotation.z,-.4+Math.sin(tg*12)*.5,wv)}
 // voisin : arrive à droite, ouvre la porte, la tient, puis repart
 const nx=tg<5.8?9.5:tg<7.0?lerp(9.5,1.9,E((tg-5.8)/1.2)):tg<13.9?1.9:lerp(1.9,9.5,E((tg-13.9)/1.6));
 NEI.g.position.set(nx,0,2.3);NEI.g.rotation.y=-.5;NEI.y0=0;animChar(NEI,tg,0,'talk');
 const pull=tg>7.0&&tg<13.9?E((tg-7.0)/.4):0;
 if(pull>.01){NEI.aL.rotation.x=lerp(NEI.aL.rotation.x,-1.7,pull);NEI.aL.rotation.z=lerp(NEI.aL.rotation.z,.5,pull)}
 // sueur du voisin (porte lourde) 11.1–13.8
 const sw=E((tg-11.1)/.3)*(1-E((tg-13.7)/.2));
 SW.forEach((s,i)=>{s.material.opacity=.9*sw;s.position.set(nx-.35+i*.35,4.3+((tg*1.4+i*.4)%1)*-.5,2.4)});
 const cm=KEY(tg,CAM);camera.position.set(cm[0]+Math.sin(tg*.8)*.3,cm[1]+Math.cos(tg*1.1)*.12,cm[2]);camera.lookAt(cm[3]+Math.sin(tg*.8)*.3,cm[4],cm[5]);R.render(scene,camera)};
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
