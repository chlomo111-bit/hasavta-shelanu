"""השכנים 03.12 : « למה המים החמים לא מגיעים מיד ? » : immeuble en coupe, chauffe-eau, tuyau qui refroidit, robinet, boucle de recirculation.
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
const hemi=new THREE.HemisphereLight(0xffffff,0x6a5a80,.6);scene.add(hemi);
const sun=new THREE.DirectionalLight(0xfff0d8,.5);sun.position.set(-30,60,80);scene.add(sun);
const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.8,emissive:e||0,emissiveIntensity:ei||0});
const B=(c)=>new THREE.MeshBasicMaterial({color:c});
const box=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||scene).add(b);return b};
const FH=3.4,W=10,DP=7,NF=5,BZ=-DP/2;
const WALLS=[0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A];
for(let f=0;f<NF;f++){const y=f*FH;const g=new THREE.Group();g.position.set(0,y,0);scene.add(g);
  box(W+.6,.3,DP+.4,M(0xa59ec8),0,.15,0,g);
  box(W,FH-.3,.3,M(WALLS[f],WALLS[f],.05),0,.3+(FH-.3)/2,BZ,g);
  box(.3,FH-.3,DP,M(0x8d86a8),-W/2,.3+(FH-.3)/2,0,g);box(.3,FH-.3,DP,M(0x8d86a8),W/2,.3+(FH-.3)/2,0,g);
  if(f<NF-1&&f>0){box(1.6,2.4,.12,M(0xC9784A),-2.6,.3+1.2,BZ+.2,g)}
}
box(W+1,.4,DP+.6,M(0x3a3660),0,NF*FH+.2,0);
// ---- tuyaux : segments colorés selon la température
const PZ=BZ+.3, PR=.2;
const cold=new THREE.Color(0x3aa0ff), hot=new THREE.Color(0xff6a10), gray=new THREE.Color(0x9aa0b4);
function mkPath(pts){const segs=[];let L=0;const N=[];for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];const l=Math.hypot(b[0]-a[0],b[1]-a[1]);N.push(l);L+=l}
  let acc=0;for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1];const l=N[i];const n=Math.max(1,Math.round(l/.35));for(let k=0;k<n;k++){const u0=k/n,u1=(k+1)/n;const x0=a[0]+(b[0]-a[0])*u0,y0=a[1]+(b[1]-a[1])*u0,x1=a[0]+(b[0]-a[0])*u1,y1=a[1]+(b[1]-a[1])*u1;
    const horiz=Math.abs(b[0]-a[0])>Math.abs(b[1]-a[1]);const len=Math.hypot(x1-x0,y1-y0)+.02;
    const m=new THREE.MeshStandardMaterial({color:0x3aa0ff,emissive:0x1060c0,emissiveIntensity:.3,roughness:.4});
    const me=new THREE.Mesh(new THREE.BoxGeometry(horiz?len:PR*2,horiz?PR*2:len,PR*2),m);me.position.set((x0+x1)/2,(y0+y1)/2,PZ);scene.add(me);
    segs.push({m,s:(acc+l*(u0+u1)/2)/L,x:(x0+x1)/2,y:(y0+y1)/2})}acc+=l}
  return {segs,L,pts}}
const TOPY=4*FH+2.0, TAPX=1.6, RX=3.9, RETX=4.6, HY=2.35;
// chemin principal : chauffe-eau -> colonne montante -> branche vers le robinet
const MAIN=mkPath([[3.2,HY],[RX,HY],[RX,TOPY-.7],[TAPX,TOPY-.7],[TAPX,TOPY]]);
// retour de la boucle : sommet de la colonne -> descente -> pompe
const RET=mkPath([[RX,TOPY-.7],[RX,TOPY+.5],[RETX,TOPY+.5],[RETX,1.0],[4.05,1.0]]);
// évacuation (gris) sous le robinet
box(.26,TOPY-.8-1.0,.26,M(0x8a8fa5),0.5,(TOPY-.8+1.0)/2-0.0,PZ);
box(5.6,.26,.26,M(0x8a8fa5),-2.3,1.0,PZ);
// chauffe-eau
const heater=new THREE.Mesh(new THREE.CylinderGeometry(.8,.8,2.1,32),M(0xe9e6f0,0xff5a00,.0));heater.position.set(2.45,.3+1.05,-2.7);scene.add(heater);
const hband=new THREE.Mesh(new THREE.CylinderGeometry(.83,.83,.35,32),new THREE.MeshStandardMaterial({color:0xff7a1a,emissive:0xff5a00,emissiveIntensity:.9}));hband.position.set(2.45,.3+1.05,-2.7);scene.add(hband);
box(.5,.14,.14,M(0x9aa0b4),3.0,HY,PZ+.0);
// pompe
const pump=new THREE.Group();pump.position.set(4.1,1.0,-2.9);scene.add(pump);
const pb=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,.9,28),new THREE.MeshStandardMaterial({color:0x8b5cf6,emissive:0x5b2cc0,emissiveIntensity:.25}));pb.rotation.z=Math.PI/2;pump.add(pb);
const fan=new THREE.Group();pump.add(fan);fan.position.set(.0,0,.52);for(let i=0;i<3;i++){const bl=box(.12,.7,.05,B(0xffffff),0,0,0,fan);bl.rotation.z=i*Math.PI/3}
// robinet + évier à l'étage du haut
const sink=box(2.2,.9,1.6,M(0xdfe6f2),TAPX,4*FH+.3+.45,-2.5);
box(1.7,.06,1.2,M(0x2c3550),TAPX,4*FH+.3+.92,-2.5);
box(.14,.32,.14,M(0xc0c6d6),TAPX,TOPY+.15,PZ);
const spout=box(.14,.14,.95,M(0xc0c6d6),TAPX,TOPY+.3,PZ+.5);
const handle=box(.4,.08,.1,M(0xe53935),TAPX+.25,TOPY+.45,PZ);
// gouttes + vapeur
const drops=[];for(let i=0;i<10;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.09,10,8),new THREE.MeshBasicMaterial({color:0x3aa0ff}));d.visible=false;scene.add(d);drops.push(d)}
const dd=[];for(let i=0;i<8;i++){const d=new THREE.Mesh(new THREE.SphereGeometry(.12,10,8),new THREE.MeshBasicMaterial({color:0x3aa0ff}));d.visible=false;scene.add(d);dd.push(d)}
const steam=[];for(let i=0;i<8;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.22,10,8),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0,depthWrite:false}));scene.add(s);steam.push(s)}
const pulses=[];for(let i=0;i<10;i++){const p=new THREE.Mesh(new THREE.SphereGeometry(.17,12,10),B(0xfff0b0));p.visible=false;scene.add(p);pulses.push(p)}
// personnage narrateur (pull jaune) à l'étage du haut
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.25);NARR.g.position.set(-.6,4*FH+.3,-1.0);NARR.g.rotation.y=.45;
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const lerp=(a,b,k)=>a+(b-a)*k;
const KEY=(t,ks)=>{if(t<=ks[0][0])return ks[0].slice(1);for(let i=0;i<ks.length-1;i++){const a=ks[i],b=ks[i+1];if(t<=b[0]){const k=E((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],k))}}return ks[ks.length-1].slice(1)};
const CAM=[
[0,1.3,17.1,11.8, 1.2,16.6,-3],
[2.0,1.9,16.9,11.6, 2.2,16.3,-3],
[4.0,3.4,3.8,10.5, 3.0,3.4,-3],
[4.9,3.0,9.0,17.5, 2.6,8.5,-3],
[7.4,2.8,10.5,15.5, 2.4,9.8,-3],
[8.4,1.7,16.9,11.2, 1.7,16.3,-3],
[9.0,1.2,12.0,15.5, 1.5,11.4,-3],
[10.2,0.5,8.8,21.0, 1.0,8.4,-3],
[10.9,3.6,3.2,11.0, 3.6,2.6,-3],
[12.3,3.8,7.0,13.5, 3.6,6.4,-3],
[13.6,2.8,13.2,12.0, 2.4,12.6,-3],
[14.1,1.8,16.9,11.2, 1.7,16.3,-3],
[15.0,1.5,17.0,11.5, 1.4,16.5,-3],
[17.8,0.8,16.7,10.4, 1.0,16.4,-3]];
const SEG=(t)=>t;
window.F=function(o){const tg=o.tg,am=o.amp||0;
 // front chaud (phase 1 : eau qui coule, tuyau froid se vide)
 const tapOpen=(tg>=4.9&&tg<9.0)||(tg>=14.0&&tg<16.6);
 const fr1=tg<4.9?0:tg<8.4?(tg-4.9)/3.5:1;
 const loopOn=tg>=10.7;const frL=(tg-10.7)/1.7; // 0..1 sur la boucle (main puis retour)
 function temp(path,s,isRet){
  let T=0;
  if(tg<9.0){T=(!isRet&&s<fr1)?1:0}
  else if(tg<10.7){T=Math.max(0,1-(tg-9.0)/1.6)*(isRet?0:1)}
  if(loopOn){const u=isRet?.7+.3*s:.7*s;const h=u<frL?1:0;T=Math.max(T,h)}
  return T}
 [[MAIN,false],[RET,true]].forEach(([P,isRet])=>P.segs.forEach(sg=>{const T=temp(P,sg.s,isRet);const wob=(tapOpen&&!isRet)?(.5+.5*Math.sin(sg.s*38-tg*11)):0;
   sg.m.color.copy(cold).lerp(hot,T);sg.m.emissive.copy(new THREE.Color(0x1060c0)).lerp(new THREE.Color(0xff3a00),T);sg.m.emissiveIntensity=.35+.25*wob+(T>0.5?.25:0)}));
 hband.material.emissiveIntensity=.8+.2*Math.sin(tg*5);
 // robinet : poignée
 handle.rotation.z=tapOpen?-.9:0;
 // température à la sortie
 const outT=temp(MAIN,1,false);
 // gouttes du robinet
 drops.forEach((d,i)=>{d.visible=tapOpen;if(tapOpen){const k=((tg*2.4+i/10)%1);d.position.set(TAPX,TOPY+.2-k*1.0,PZ+.96);d.material.color.copy(cold).lerp(hot,outT)}});
 // gouttes dans l'évacuation (coulent vers le bas)
 const ev=(tg>=5.1&&tg<9.2)||(tg>=14.2&&tg<16.8);
 dd.forEach((d,i)=>{d.visible=ev;if(ev){const k=((tg*.7+i/8)%1);d.position.set(0.5,TOPY-.8-k*(TOPY-1.8),PZ+.2);d.material.color.copy(cold).lerp(hot,(tg>8.4?1:0)*1)}});
 // vapeur quand l'eau chaude sort
 steam.forEach((s,i)=>{const on=tapOpen&&outT>.5;const k=((tg*.9+i/8)%1);s.position.set(TAPX+(i%2?.2:-.2)*k*1.5,TOPY+.5+k*1.6,PZ+.9);s.material.opacity=on?(.55*(1-k)):0;s.scale.setScalar(.6+k*1.4)});
 // pompe + impulsions de la boucle
 fan.rotation.z=loopOn?tg*14:0;
 pulses.forEach((p,i)=>{p.visible=tg>=11.5;if(p.visible){const u=((tg*.22+i/10)%1);const total=MAIN.L-0.7-0.3+RET.L;
   // chemin de boucle : colonne montante (x=RX) puis retour (x=RETX)
   const up=(TOPY+.5-HY),dn=(TOPY+.5-1.0),tl=up+dn;const d=u*tl;
   if(d<up){p.position.set(RX,HY+d,PZ+.02)}else{const e=d-up;p.position.set(RETX,TOPY+.5-e,PZ+.02)}}});
 NARR.y0=4*FH+.3;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 if(tg>4.8&&tg<5.6){const k=E((tg-4.8)/.3)*(1-E((tg-5.3)/.3));NARR.aR.rotation.z=-(.12+1.0*k);NARR.aR.rotation.x=-.2-.5*k}
 if(tg>15.9&&tg<17.7){const k=E((tg-15.9)/.3);NARR.aR.rotation.z=-(.12+1.2*k);NARR.aR.rotation.x=-.2-.5*k}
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
