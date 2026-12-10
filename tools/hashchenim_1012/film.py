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
const D=21.09;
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
// ---------- immeuble en coupe : x de -12 à 8.4 ; rez 0..6.4 ; dalle 6.4..7.2 ; étage 7.2..13.6
const X0=-12,X1=8.4,YS=6.8;
box(40,.4,30,M(0xb9c9a0),-1.5,-.2,4);
const upBack=box(21,6.4,.5,M(0xF6D6A8),-1.8,10.4,-1.4);
const loBack=box(21,6.4,.5,M(0x8fb0d4),-1.8,3.2,-1.4);
box(21,.35,.7,M(0xb89a6a),-1.8,7.4,-1.0);box(21,.35,.7,M(0x9fb4cc),-1.8,.2,-1.0);
for(let k=-10;k<=6;k++)box(.05,6.4,.02,M(0xe3c08a),k*1.2-.6,10.4,-1.12);
box(21,.5,6,M(0x8e8a94),-1.8,13.85,1.6);
// dalle
const SL=box(21,.9,6,M(0x8e8c96),-1.8,YS,1.6);
// plafond du bas (plaque fine qui vibre comme un tambour)
const CEIL=box(20.4,.16,5.6,M(0xb9b4c4),-1.8,6.28,1.6);
// colonnes / murs porteurs
const colL=box(1,13.6,6,M(0x8e8c96),X0-.2,6.8,1.6),colR=box(1,13.6,6,M(0x8e8c96),X1+.5,6.8,1.6);
// plaque de glow rouge posée devant : segments
const GL=[];const mkGlow=(w,h,x,y,kind,pa,pb)=>{const m=new THREE.MeshBasicMaterial({color:0xff3b2e,transparent:true,opacity:0});const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,.1),m);b.position.set(x,y,4.62);scene.add(b);GL.push({b,m,x,y,kind});};
for(let i=0;i<42;i++){const x=X0+.3+i*.5;mkGlow(.5,.9,x,YS,'s')}
for(let j=0;j<26;j++){const y=.3+j*.5;if(Math.abs(y-YS)<.5)continue;mkGlow(1,.5,X1+.5,y,'r');mkGlow(1,.5,X0-.2,y,'l')}
// décor haut : fenêtre + tapis
box(2.6,3.2,.2,M(0x7ac0ff,0x7ac0ff,.35),-6,10.6,-1.05);box(2.9,.2,.3,M(0xFFC24B),-6,8.9,-.95);
box(5,.12,3,M(0xC0504D),3.4,7.3,2.2);
// décor bas : cadre + lampe suspendue + brique
const FRAME=new THREE.Group();FRAME.position.set(6.3,4.6,-.9);scene.add(FRAME);box(1.5,1.9,.12,M(0xFFC24B),0,0,0,FRAME);box(1.2,1.6,.14,M(0x7a6aa8),0,0,.02,FRAME);
const LAMP=new THREE.Group();LAMP.position.set(5.6,6.2,1.0);scene.add(LAMP);box(.06,1.3,.06,M(0x333333),0,-.65,0,LAMP);const lamp=new THREE.Mesh(new THREE.ConeGeometry(.7,.7,16),M(0xffe08a,0xffd060,.6));lamp.position.y=-1.5;LAMP.add(lamp);
const WALL=box(2.2,6.1,3,M(0xb5503c),-1.3,3.05,1.6);for(let r=0;r<12;r++)box(2.22,.05,3.02,M(0x8f3a2b),-1.3,.5+r*.5,1.6);
// haut-parleur (côté gauche du mur)
const SPK=box(1.6,2.6,1.2,M(0x222228),-5.4,1.35,1.6);box(1.0,1.0,.1,M(0x666672),-4.62,1.8,2.25);box(.55,.55,.1,M(0x666672),-4.62,.8,2.25);
// ---------- ondes bleues (air) et anneaux d'impact
const BARS=[];for(let i=0;i<48;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.34,1,.3),B(0x4aa8ff,0));b.visible=false;scene.add(b);BARS.push(b)}
const SHK=new THREE.Mesh(new THREE.TorusGeometry(1,.14,8,32),B(0xff3b2e,.8));SHK.rotation.x=Math.PI/2;SHK.visible=false;scene.add(SHK);
const SHK2=new THREE.Mesh(new THREE.TorusGeometry(1,.1,8,32),B(0xffb020,.7));SHK2.rotation.x=Math.PI/2;SHK2.visible=false;scene.add(SHK2);
const STARS=[];for(let i=0;i<4;i++){const s=new THREE.Mesh(new THREE.OctahedronGeometry(.5,0),B(0xffd23a));s.visible=false;scene.add(s);STARS.push(s)}
// ---------- personnages
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);NARR.g.scale.setScalar(1.3);NARR.g.rotation.y=-.2;
const NEI=mkChar({shirt:0x4a78e0,hair:0xbdbdbd,skin:0xe3b48e,ph:1.3});scene.add(NEI.g);NEI.g.scale.setScalar(1.3);NEI.g.rotation.y=.15;
const NX=3.4;
// ---------- événements
const IMP=[[2.1,1],[6.9,.8],[7.6,.8],[8.3,.8],[9.0,.8],[9.7,.8],[10.4,.8],[12.3,.8],[13.5,.8],[14.7,.8],[16.2,.9]];
const EARS=[[3.45,5.6],[7.1,11.0],[14.3,18.4]];
const BLUE_UP=[[4.0,.15],[5.9,.15]];// ondes d'air du narrateur qui meurent vite
const SPKEM=[];for(let t=11.9;t<15.6;t+=.5)SPKEM.push(t);
const CAM=[
[0,   2.8,10.2,15.5,  2.8,10.2,0],
[1.5, 3.4,11.2,9.5,   3.4,11.2,0],
[2.55,3.4,11.2,9.5,   3.4,11.2,0],
[3.3,3.4,3.9,8.5,     3.4,3.9,0],
[4.4, 3.0,10.6,13,    3.0,10.6,0],
[6.5, 3.6,10.6,8.2,   3.4,10.6,0],
[8.0, 1.8,10.4,10.5,  1.8,10.4,0],
[9.6, -1,10.5,19,     -1,10.5,0],
[10.9,3.4,5.6,9,      3.4,5.6,0],
[12.0,-0.9,3.5,16,    -0.9,3.5,0],
[14.2,-0.5,3.5,14.5,  -0.5,3.5,0],
[15.7,3.4,4.1,7.6,    3.4,4.1,0],
[17.0,3.2,9.4,14.5,   3.2,9.4,0],
[19.0,3.0,10.0,16.5,  3.0,10.0,0],
[D,   2.8,10.2,19.5,  2.8,10.2,0]];
window.F=function(o){const tg=o.tg,am=o.amp||0;
 // impact : decay
 let kn=0,lastd=9,la=0;IMP.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<1.2){const v=a*Math.exp(-d*5.5);if(v>kn){kn=v;lastd=d;la=a}}});
 // pas du narrateur : saut avant l'impact
 let lift=0;IMP.forEach(([t,a])=>{const d=t-tg;if(d>=0&&d<.3)lift=Math.max(lift,.55*Math.sin((1-d/.3)*Math.PI*.5+0)*((a>.85)?1:.7)*(1-d/.3>0?1:0))});
 // ^ montée progressive puis chute brutale à l'impact
 NARR.g.position.set(NX,7.2+lift,2.2);
 NARR.y0=7.2;animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 const stepp=IMP.some(([t])=>tg>t-.35&&tg<t+.2);
 if(stepp){NARR.aL.rotation.x=-.5;NARR.aR.rotation.x=.3;NARR.body.rotation.z=.06}
 // voisin du bas
 const ear=EARS.reduce((m,[a,b])=>Math.max(m,E((tg-a)/.15)*(1-E((tg-b)/.25))),0);
 NEI.g.position.set(NX,0+.28*kn*(ear>.1?1:0),2.2);NEI.y0=0;animChar(NEI,tg,0,'talk');
 NEI.head.rotation.x=-.5*ear-.05;NEI.aL.rotation.z=lerp(NEI.aL.rotation.z,1.0,ear);NEI.aR.rotation.z=lerp(NEI.aR.rotation.z,-1.0,ear);
 NEI.aL.rotation.x=lerp(NEI.aL.rotation.x,-2.6,ear);NEI.aR.rotation.x=lerp(NEI.aR.rotation.x,-2.6,ear);
 NEI.mo.scale.y=lerp(NEI.mo.scale.y,3.2,ear*(.5+.5*Math.sin(tg*30)));
 // vibrations
 CEIL.position.y=6.28+Math.sin(tg*70)*.1*kn;CEIL.scale.y=1+Math.abs(Math.sin(tg*70))*2*kn;
 CEIL.material.color.setRGB(.73+.27*kn,.71-.4*kn,.77-.5*kn);
 LAMP.rotation.z=Math.sin(tg*22)*.28*kn;FRAME.rotation.z=Math.sin(tg*45)*.12*kn;FRAME.position.y=4.6+Math.sin(tg*80)*.05*kn;
 SL.position.y=YS+Math.sin(tg*66)*.05*kn;
 // glow rouge : de l'impact vers les bords
 GL.forEach(g=>{let h=0;IMP.forEach(([t,a])=>{const d=tg-t;if(d<0||d>1.6)return;const sp=7;let dist;if(g.kind==='s')dist=Math.abs(g.x-NX);else if(g.kind==='r')dist=(X1+.5-NX)+Math.abs(g.y-YS);else dist=(NX-(X0-.2))+Math.abs(g.y-YS);
  const w=2.2;const v=a*Math.max(0,1-Math.abs(dist-sp*d)/w)*Math.exp(-d*1.2);if(v>h)h=v});g.m.opacity=Math.min(.9,h);});
 // anneau d'impact aux pieds
 let shv=false;IMP.forEach(([t,a])=>{const d=tg-t;if(d>=0&&d<.5){shv=true;const k=d/.5;SHK.visible=SHK2.visible=true;SHK.position.set(NX,7.3,2.2);SHK2.position.set(NX,7.3,2.2);SHK.scale.set(.6+k*3.2*a,.6+k*3.2*a,1);SHK2.scale.set(.4+k*2.0*a,.4+k*2.0*a,1);SHK.material.opacity=.85*(1-k);SHK2.material.opacity=.7*(1-k)}});
 if(!shv){SHK.visible=SHK2.visible=false}
 // étoiles d'impact sur le plafond du bas (au-dessus du voisin)
 STARS.forEach((s,i)=>{const v=kn>.2&&la>0?kn:0;s.visible=v>.2;if(s.visible){s.position.set(NX+(i-1.5)*1.5,6.0-(i%2)*.15,3.2);s.scale.set(v*.9+.15,v*.9+.15,.15);s.rotation.z=i+tg*4}});
 // ondes bleues : barres qui avancent
 BARS.forEach(b=>{b.visible=false});let bi=0;
 const addBar=(x,y,h,alpha)=>{if(bi>=BARS.length)return;const b=BARS[bi++];b.visible=alpha>.02;b.position.set(x,y,2.2);b.scale.set(1,h,1);b.material.opacity=Math.max(0,alpha)};
 SPKEM.forEach(t0=>{const d=tg-t0;if(d<0||d>1.5)return;const v=5.5;const xw=-2.5;for(let k=0;k<3;k++){const x=-4.3+(d-k*.12)*v;if(d-k*.12<0)continue;if(x<xw){addBar(x,1.7,2.0+k*.9,1)}else{const bd=(x-xw)/v;addBar(xw-bd*v*.55,1.7,2.0+k*.9,Math.max(0,.9-bd*3))}}
  if((-4.4+d*v)>=xw&&d<.9){/* flash au mur */}});
 // flash sur le mur au moment de l'arrêt
 let wf=0;SPKEM.forEach(t0=>{const d=tg-t0-(-2.5+4.3)/5.5;if(d>=0&&d<.25)wf=Math.max(wf,1-d/.25)});WALL.material.emissive.setRGB(.5*wf,.2*wf,.1*wf);WALL.material.emissiveIntensity=wf>0?1:0;
 BLUE_UP.forEach(([t0])=>{const d=tg-t0;if(d>=0&&d<.8){for(let k=0;k<3;k++){const dd=d-k*.1;if(dd<0)continue;addBar(NX-1.2-dd*3.2,9.2,1.4+k*.4,Math.max(0,.8-dd*1.6));addBar(NX+1.2+dd*3.2,9.2,1.4+k*.4,Math.max(0,.8-dd*1.6))}}});
 // caméra
 const c=KEY(tg,CAM);const sx=Math.sin(tg*61)*.14*kn,sy=Math.cos(tg*53)*.1*kn;camera.position.set(c[0]+sx,c[1]+sy,c[2]);camera.lookAt(c[3],c[4],c[5]);R.render(scene,camera)};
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
