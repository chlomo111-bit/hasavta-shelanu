"""השכנים 30.11 : « למה המעלית לא נופלת ? » (chaîne de valeur). Scène 3D : immeuble en coupe, cage d'ascenseur,
cabine + 6 câbles, mâchoires de sécurité sur les rails, frein moteur (ressort : fermé par défaut, le courant l'ouvre).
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
const FH=3.2,W=12,DP=8,NF=10,ACC=NF*FH;
box(500,.2,500,M(0x2f2a4a),0,-.1,0);
function cityTex(seed){const c=document.createElement('canvas');c.width=64;c.height=256;const g=c.getContext('2d');g.fillStyle='#2e3262';g.fillRect(0,0,64,256);let s=seed;const r=()=>{s=(s*16807)%2147483647;return s/2147483647};
 for(let y=4;y<256;y+=10)for(let x=4;x<64;x+=10)if(r()<.62){g.fillStyle=r()<.8?'#ffd98a':'#9fd8ff';g.fillRect(x,y,6,6)}return new THREE.CanvasTexture(c)}
let s=91;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647};
for(let i=0;i<46;i++){const a=rnd()*Math.PI*2,rr=40+rnd()*160;const x=Math.cos(a)*rr,z=Math.sin(a)*rr-30;if(Math.abs(x)<22&&z>-25)continue;
 const h=14+rnd()*45,w=7+rnd()*10;const t=cityTex(i*7+3);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(w/16,h/40);
 box(w,h,w,new THREE.MeshStandardMaterial({map:t,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.8,roughness:.9}),x,h/2,z)}
// immeuble en coupe : dalles gauche/droite, cage au centre (x -2.4..2.4)
const WALLS=[0xF6D6A8,0xBFE3FF,0xFFC7D9,0xCDEBB5,0xFFE59A,0xE2CCFF,0xFFD0A8,0xFFE08A,0xBFE3FF,0xFFC7D9];
for(let f=0;f<NF;f++){const y=f*FH;const g=new THREE.Group();g.position.y=y;scene.add(g);
  const sl=(x0,x1)=>box(x1-x0,.3,DP+.4,M(0xa59ec8),(x0+x1)/2,.15,0,g);sl(-W/2-.3,-2.4);sl(2.4,W/2+.3);
  box(W-4.8,FH-.3,.3,M(WALLS[f]),-(W/2+2.4)/2+0,.3+(FH-.3)/2,-DP/2,g).scale.x=1;
  box(3.6,FH-.3,.3,M(WALLS[f]),-4.2,.3+(FH-.3)/2,-DP/2,g);box(3.6,FH-.3,.3,M(WALLS[(f+3)%10]),4.2,.3+(FH-.3)/2,-DP/2,g);
  box(.3,FH-.3,DP,M(0x8d86a8),-W/2,.3+(FH-.3)/2,0,g);box(.3,FH-.3,DP,M(0x8d86a8),W/2,.3+(FH-.3)/2,0,g);
  const L=new THREE.PointLight(0xfff0c8,.4,14,1.6);L.position.set(f%2?-4:4,FH-.6,2);g.add(L)}
// fond sombre de la cage + rails
box(4.8,ACC+5,.2,M(0x1c1a30),0,(ACC+5)/2,-DP/2+.15);
const RAILX=1.75,CZ=-0.6;
[-1,1].forEach(sx=>box(.22,ACC+4,.4,M(0xc9d0e0,0x303848,.3),sx*RAILX,(ACC+4)/2,CZ));
// salle des machines sur le toit
box(W+1,.6,DP+1,M(0x44406a),0,ACC+.3,0);
box(.3,3.6,DP,M(0x6a6498),-W/2,ACC+2.4,0);box(.3,3.6,DP,M(0x6a6498),W/2,ACC+2.4,0);box(W,3.6,.3,M(0x5a5488),0,ACC+2.4,-DP/2);
box(W+1,.4,DP+1,M(0x3a3660),0,ACC+4.4,0);
const DY=ACC+2.2;                       // hauteur du haut des câbles
// poulie (axe x) + moteur/frein (disque, axe z) à droite
const drum=new THREE.Mesh(new THREE.CylinderGeometry(1.2,1.2,3.4,28),M(0x8a93a8,0x202838,.3));drum.rotation.z=Math.PI/2;drum.position.set(0,DY,CZ+1.2);scene.add(drum);
const disc=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.0,.7,32),M(0x5a6a88,0x203050,.4));disc.rotation.x=Math.PI/2;disc.position.set(4.4,DY,CZ+1.2);scene.add(disc);
const spoke=box(1.7,.16,.1,M(0xdfe6f7),4.4,DY,CZ+1.6);disc.add&&0;
const axle=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,4.6,12),M(0xaab3c8));axle.rotation.z=Math.PI/2;axle.position.set(2.2,DY,CZ+1.2);scene.add(axle);
const shoeL=box(.5,1.5,.9,M(0xe5484D,0x801010,.6),0,DY,CZ+1.2),shoeR=box(.5,1.5,.9,M(0xe5484D,0x801010,.6),0,DY,CZ+1.2);
const springL=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,1,10),M(0xffd24a,0x7a5a00,.8));springL.rotation.z=Math.PI/2;scene.add(springL);
const springR=springL.clone();scene.add(springR);
const bulb=new THREE.Mesh(new THREE.SphereGeometry(.55,18,14),new THREE.MeshBasicMaterial({color:0x333333}));bulb.position.set(4.4,DY+2.3,CZ+1.4);scene.add(bulb);
// cabine
const car=new THREE.Group();scene.add(car);const CW=1.2,CH=2.7;
box(2*CW+.2,.2,2.6,M(0xdad2b8),0,.1,0,car);box(2*CW+.2,.2,2.6,M(0xc0b898),0,CH,0,car);
box(2*CW,CH,.15,M(0xf0e4c4),0,CH/2,-1.25,car);box(.15,CH,2.6,M(0xe8dcb8),-CW,CH/2,0,car);box(.15,CH,2.6,M(0xe8dcb8),CW,CH/2,0,car);
box(.12,CH-.1,.12,M(0xaab),-CW+.1,CH/2,1.3,car);box(.12,CH-.1,.12,M(0xaab),CW-.1,CH/2,1.3,car);
box(2*CW+.2,.35,.15,M(0xFFC24B,0xb07800,.7),0,CH-.25,1.3,car);
const JL=box(.3,.55,1.1,M(0x3fa7ff,0x1060a0,.6),0,.55,0,car),JR=box(.3,.55,1.1,M(0x3fa7ff,0x1060a0,.6),0,.55,0,car);
const pax=[];[[-.62,0xE5484D],[0,0x2fbf71],[.62,0xC792EA]].forEach((a,i)=>{const c=mkChar({shirt:a[1],hair:[0x2a160c,0x111111,0x5a2a10][i],long:i==2,skin:[0xf1c7a2,0xe8b48a,0xd9a37a][i],ph:i*.9});c.g.scale.setScalar(.72);c.g.position.set(a[0],.25,-.2);car.add(c.g);pax.push(c)});
// câbles (6) : haut fixe + bas sur la cabine
const NR=6,rx=i=>-1.0+i*(2.0/(NR-1));const SNAP=[5.0,5.2,5.4,5.6,5.8,6.95];
const ropeM=M(0xdfe4f0,0x404860,.5),ropeHot=M(0xff8a1f,0xff6a00,.9);
const ropes=[];for(let i=0;i<NR;i++){const m=ropeM.clone();const full=box(.11,1,.11,m,rx(i),0,CZ);const up=box(.11,1,.11,m,rx(i),0,CZ);const lo=box(.11,1,.11,m,rx(i),0,CZ);ropes.push({full,up,lo,m})}
const BKY=ACC-4.4;   // point de rupture visible
const puffs=[];for(let i=0;i<NR;i++){const p=box(.6,.6,.6,new THREE.MeshBasicMaterial({color:0xffe27a}),rx(i),BKY,CZ+.3);p.visible=false;puffs.push(p)}
const sparks=[];for(let i=0;i<22;i++){sparks.push(box(.12,.12,.12,new THREE.MeshBasicMaterial({color:i%2?0xffd24a:0xff8a1f}),0,0,0))}
const flash=box(3,3,.1,new THREE.MeshBasicMaterial({color:0xfff2b0,transparent:true,opacity:0}),0,0,CZ+1.8);
// personnage-narrateur (pull jaune)
const NARR=mkChar({shirt:0xFFC24B,hair:0x2a160c,skin:0xf1c7a2,ph:0});scene.add(NARR.g);
// altitudes : la cabine part de l'étage 7, s'arrête à l'étage 4
const Y0=7*FH,YS=4*FH,TF=7.0,TB=8.5,G=7.0;
const fall=Math.sqrt(0)||0;
function carY(t){if(t<TF)return Y0+.02*Math.sin(t*5);const d=t-TF;const tb=TB-TF;
 const y1=Y0-.5*G*tb*tb;const v=G*tb;
 if(t<TB)return Y0-.5*G*d*d;
 const dist=y1-YS;const a=v*v/(2*dist);const tstop=v/a;const e=t-TB;
 if(e<tstop)return y1-(v*e-.5*a*e*e);return YS+.04*Math.exp(-(e-tstop)*6)*Math.sin((e-tstop)*30)}
const E=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
window.F=function(o){const tg=o.tg,am=o.amp||0;const cy=carY(tg);car.position.set(0,cy,CZ);
 const stopped=tg>TB+.35;
 pax.forEach((c,i)=>{animChar(c,tg,Math.min(1,am*.6),'talk');if(tg>TF&&tg<TB+.35)c.g.position.y=.25+.12*Math.abs(Math.sin(tg*30+i)),c.aL.rotation.z=1.4,c.aR.rotation.z=-1.4;});
 // câbles
 const roofY=cy+CH;
 ropes.forEach((r,i)=>{const sn=tg>=SNAP[i];const hot=(tg>=5.9&&i==5&&!sn)||(tg>=2.0&&tg<4.4&&0);
  r.m.color.set(hot?0xff8a1f:0xdfe4f0);r.m.emissive.set(hot?0xff6a00:0x404860);r.m.emissiveIntensity=hot?.9:.5;
  const topY=DY-.8;
  r.full.visible=!sn;if(!sn){const L=topY-roofY;r.full.scale.y=L;r.full.position.y=roofY+L/2}
  r.up.visible=sn;r.lo.visible=sn;if(sn){const Lu=topY-BKY+.3*Math.sin(tg*9+i)*Math.min(1,(tg-SNAP[i])*3);r.up.scale.y=Lu;r.up.position.y=BKY+Lu/2-.0;
    const Ll=1.3;r.lo.scale.y=Ll;r.lo.position.y=roofY+Ll/2}
  const pe=tg-SNAP[i];puffs[i].visible=(pe>=0&&pe<.35);if(puffs[i].visible){const k=pe/.35;puffs[i].scale.setScalar(.35+1.1*k);puffs[i].material.opacity=1}});
 // mâchoires de sécurité
 const eng=tg>=TB?E((tg-TB)/.12):0;const gap=.28*(1-eng);
 JL.position.x=-(CW+.42-gap*.5-.0)+0;JR.position.x=(CW+.42-gap*.5);JL.position.x=-(RAILX-.24-.0-gap);JR.position.x=(RAILX-.24-gap);
 [JL,JR].forEach(j=>{j.material.color.set(eng>.5?0xff8a1f:0x3fa7ff);j.material.emissive.set(eng>.5?0xff4a00:0x1060a0);j.material.emissiveIntensity=eng>.5?1.4:.6;j.scale.y=1+eng*.25});
 // étincelles aux rails
 sparks.forEach((p,i)=>{const e=tg-TB-i*.012;const on=e>0&&e<.9;p.visible=on;if(on){const sx=i%2?1:-1;p.position.set(sx*(RAILX+.1+e*(1.2+(i%5)*.4)),cy+.5-e*(1.5+(i%4))*.6+.9*(1-Math.abs(Math.sin(i*1.3))),CZ+(i%3-1)*.35);p.scale.setScalar(1-e*.9)}});
 flash.position.y=cy+1.4;flash.material.opacity=(tg>=TB&&tg<TB+.18)?.55*(1-(tg-TB)/.18):0;
 // frein moteur : ouvert (courant) entre 13.7 et 15.6, fermé sinon
 const powered=(tg>=13.7&&tg<15.62);const openK=powered?E((tg-13.7)/.18):(tg>=15.62?1-E((tg-15.62)/.08):0);
 const gp=.05+openK*.55;shoeL.position.x=4.4-1.0-.25-gp;shoeR.position.x=4.4+1.0+.25+gp;
 [springL,springR].forEach((sp,i)=>{const sx=i?1:-1;const len=.7+ (1-openK)*.0+openK*.5;sp.scale.y=len;sp.position.set(4.4+sx*(1.0+.25+gp+.25+len/2),DY,CZ+1.2)});
 bulb.material.color.set(powered?0x35ff7a:0xff3030);
 const spin=powered?(tg-13.7)*9:(tg>=15.62?(15.62-13.7)*9:0);disc.rotation.y=spin;spoke.visible=true;
 shoeL.material.color.set(openK>.5?0x3fa7ff:0xe5484D);shoeR.material.color.set(openK>.5?0x3fa7ff:0xe5484D);
 // narrateur
 let np,ns,nrot=-.4;const sh=o.shot;
 if(tg<8.3){np=[-3.9,7*FH+.3,1.4];ns=1.25}else if(tg<11.1){np=[-3.9,YS+.3,1.4];ns=1.25}else if(tg<17.6){np=[1.0,ACC+.9,3.2];ns=1.4;nrot=.3}else{np=[-5.0,ACC+.9,1.6];ns=1.6}
 NARR.g.position.set(...np);NARR.g.scale.setScalar(ns);NARR.g.rotation.y=nrot;NARR.y0=np[1];animChar(NARR,tg,Math.min(1,am*1.1),'talk');
 // caméra
 let cam,look;
 if(tg<4.5){const k=tg/4.5,e=E(k);cam=[-2+3.5*e,Y0+1.6+e*9.5,9+e*4];look=[0,Y0+3+e*9.5,CZ]}
 else if(tg<8.3){const k=(tg-4.5)/3.8;cam=[-1+2*k,cy+4.0,9.8-1.8*k];look=[0,cy+4.3,CZ]}
 else if(tg<11.1){const k=E((tg-8.3)/2.8);cam=[0+3.4*k,cy+4.4-4.5*k,13-6.2*k];look=[.4+1.4*k,cy+3.0-3.4*k,CZ]}
 else if(tg<17.6){const k=(tg-11.1)/6.5;cam=[3.4+2*Math.sin(k*2.2),DY+.4,10.5-1.2*k];look=[3.2+.9*k,DY+.9,CZ+1.2]}
 else{const k=(tg-17.6)/6.4;cam=[-12+14*k,ACC-6+7*k,34-6*k];look=[-1+1.5*k,ACC-5+4*k,0]}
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
