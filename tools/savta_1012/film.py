"""סבתא מזל – 10.12 « למה בצק מתפיח ? » (base reel_sveder_1711 / savta_2911) : poisson qui vole vers elle, bougies de Shabbat, rouleau du Talmud, cubes 4+3=7, table, pâte qui gonfle.
Usage : NOTEXT=1 DSF=1.2 NOSH=1 python3 tools/savta_1012/film.py <node_modules> <dossier> 3"""
import sys, os, math
from playwright.sync_api import sync_playwright
NM, OUT = sys.argv[1], sys.argv[2]; SAMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 1
R = '/home/claude/hasavta-shelanu'; FPS = 30; TOTAL = 17.1
os.makedirs(OUT, exist_ok=True)
FONTS = ''.join(f"@font-face{{font-family:Heebo;src:url(http://local/__f/heebo-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('hebrew', 'latin') for w in (400, 800, 900))

EXTRA = r"""
{const {scene,camera,controls,SPOT,skyGroup,renderer}=window.__S;const SP=SPOT.clone();
 const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.5,metalness:.1,emissive:e||0,emissiveIntensity:ei||.12});
 const GOLD=M(0xf0b429,0xb07a00,.35), WHITE=M(0xffffff,0xffffff,.25), WOOD=M(0x8a5a2b,0x2a1500,.1);
 function mkFish(){const g=new THREE.Group();
  const body=new THREE.Mesh(new THREE.SphereGeometry(.5,22,14),M(0xff8a3d,0xff5a00,.25));body.scale.set(1.2,.62,.38);g.add(body);
  const belly=new THREE.Mesh(new THREE.SphereGeometry(.5,22,14),M(0xffe2c2,0xffc080,.2));belly.scale.set(1.1,.3,.36);belly.position.y=-.14;g.add(belly);
  const tail=new THREE.Group();tail.position.x=.55;const tc=new THREE.Mesh(new THREE.ConeGeometry(.36,.62,4),M(0xff6a1d,0xff4a00,.25));tc.rotation.z=Math.PI/2;tc.scale.set(1,1,.35);tc.position.x=.3;tail.add(tc);g.add(tail);g.userData.tail=tail;
  const fin=new THREE.Mesh(new THREE.ConeGeometry(.18,.34,4),M(0xff6a1d,0xff4a00,.25));fin.position.set(.05,.36,0);fin.scale.set(1,1,.3);g.add(fin);
  const e1=new THREE.Mesh(new THREE.SphereGeometry(.1,12,10),M(0xffffff,0xffffff,.4));e1.position.set(-.42,.1,.17);g.add(e1);
  const e2=new THREE.Mesh(new THREE.SphereGeometry(.052,10,8),new THREE.MeshBasicMaterial({color:0x111111}));e2.position.set(-.46,.1,.26);g.add(e2);
  const sm=new THREE.Mesh(new THREE.TorusGeometry(.07,.016,6,12,Math.PI),new THREE.MeshBasicMaterial({color:0x8a2b00}));sm.position.set(-.58,-.02,.1);sm.rotation.z=Math.PI;sm.rotation.y=-.5;g.add(sm);
  const cr=new THREE.Group();const cb=new THREE.Mesh(new THREE.CylinderGeometry(.2,.17,.14,16,1,true),GOLD.clone());cb.material.side=THREE.DoubleSide;cr.add(cb);
  for(let i=0;i<5;i++){const a=i/5*Math.PI*2;const c=new THREE.Mesh(new THREE.ConeGeometry(.045,.14,6),GOLD);c.position.set(Math.cos(a)*.19,.13,Math.sin(a)*.19);cr.add(c)}
  cr.position.set(-.18,.4,0);cr.visible=false;g.add(cr);g.userData.crown=cr;return g}
 const FISH=mkFish();FISH.visible=false;scene.add(FISH);
 const CAND=new THREE.Group();const FLM=[];
 for(const sx of[-1,1]){const x=sx*.3;const b=new THREE.Mesh(new THREE.CylinderGeometry(.15,.2,.08,16),GOLD);b.position.set(x,.04,0);CAND.add(b);
  const st=new THREE.Mesh(new THREE.CylinderGeometry(.04,.05,.42,10),GOLD);st.position.set(x,.29,0);CAND.add(st);
  const cp=new THREE.Mesh(new THREE.CylinderGeometry(.1,.06,.08,12),GOLD);cp.position.set(x,.54,0);CAND.add(cp);
  const cd=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,.5,10),M(0xffffff,0xffffff,.3));cd.position.set(x,.83,0);CAND.add(cd);
  const f=new THREE.Mesh(new THREE.SphereGeometry(.075,12,10),new THREE.MeshBasicMaterial({color:0xffb020}));f.scale.set(.8,1.6,.8);f.position.set(x,1.17,0);f.visible=false;CAND.add(f);FLM.push(f)}
 CAND.visible=false;scene.add(CAND);
 const SCR=new THREE.Group();{const pg=new THREE.Mesh(new THREE.BoxGeometry(1.0,.8,.03),M(0xf3e3b6,0xcaa86a,.25));SCR.add(pg);
  for(let i=0;i<5;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(.78-(i%2)*.18,.045,.035),new THREE.MeshBasicMaterial({color:0x5a3a18}));l.position.set(0,.26-i*.13,.02);SCR.add(l)}
  for(const sy of[-1,1]){const r=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,1.2,12),WOOD);r.rotation.z=Math.PI/2;r.position.y=sy*.43;SCR.add(r)}}
 SCR.visible=false;scene.add(SCR);
 const CUBES=new THREE.Group();const CB=[];
 for(let i=0;i<7;i++){const c=new THREE.Mesh(new THREE.BoxGeometry(.34,.34,.34),M(i<4?0x3fa7ff:0xff7a3d,i<4?0x3fa7ff:0xff7a3d,.2));
  const r=i<4?0:1,k=i<4?i:i-4;c.position.set((k-(i<4?1.5:1))*.46,r*-.46,0);c.visible=false;CUBES.add(c);CB.push(c)}
 CUBES.visible=false;scene.add(CUBES);
 const TBL=new THREE.Group();{const pl=new THREE.Mesh(new THREE.CylinderGeometry(.6,.5,.07,28),M(0xffffff,0xffffff,.3));TBL.add(pl);
  const rim=new THREE.Mesh(new THREE.TorusGeometry(.56,.04,8,28),M(0x3fa7ff,0x3fa7ff,.3));rim.rotation.x=Math.PI/2;rim.position.y=.04;TBL.add(rim);
  const f=mkFish();f.scale.setScalar(.42);f.position.set(0,.2,0);TBL.add(f);TBL.userData.fish=f;
  const ch=new THREE.Group();const lo=new THREE.Mesh(new THREE.CylinderGeometry(.14,.14,.9,14),M(0xc9852f,0x6a3a00,.2));lo.rotation.z=Math.PI/2;ch.add(lo);
  for(let i=-3;i<=3;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.05,.3,.3),M(0xe3a84e,0x8a5a10,.25));b.position.x=i*.12;b.rotation.z=.5;ch.add(b)}
  ch.position.set(-.95,.14,0);TBL.add(ch)}
 TBL.visible=false;scene.add(TBL);
 const DGH=new THREE.Group();{const bw=new THREE.Mesh(new THREE.SphereGeometry(.62,26,12,0,Math.PI*2,Math.PI/2,Math.PI/2),M(0xb5651d,0x5a2a00,.15));bw.material.side=THREE.DoubleSide;DGH.add(bw);
  const dg=new THREE.Mesh(new THREE.SphereGeometry(.5,24,16),M(0xf6e7c6,0xf0d9a0,.3));dg.position.y=-.02;DGH.add(dg);DGH.userData.dough=dg;
  for(let i=0;i<5;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),new THREE.MeshBasicMaterial({color:0xfff6dc}));b.position.set(-.3+i*.15,.3,.35);b.userData.i=i;DGH.add(b)}}
 DGH.visible=false;scene.add(DGH);

 const YST=new THREE.Group();const YC=[];
 for(let i=0;i<8;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.SphereGeometry(.16,14,10),M(0xe8c9a0,0xc89a60,.3));g.add(b);
  const e1=new THREE.Mesh(new THREE.SphereGeometry(.045,8,6),new THREE.MeshBasicMaterial({color:0xffffff}));e1.position.set(-.06,.04,.13);g.add(e1);
  const e2=e1.clone();e2.position.x=.06;g.add(e2);
  const p1=new THREE.Mesh(new THREE.SphereGeometry(.022,6,5),new THREE.MeshBasicMaterial({color:0x111111}));p1.position.set(-.06,.04,.17);g.add(p1);const p2=p1.clone();p2.position.x=.06;g.add(p2);
  YST.add(g);YC.push(g)}
 YST.visible=false;scene.add(YST);
 const SUG=new THREE.Group();const SC=[];for(let i=0;i<6;i++){const c=new THREE.Mesh(new THREE.BoxGeometry(.1,.1,.1),M(0xffffff,0xffffff,.5));SUG.add(c);SC.push(c)}SUG.visible=false;scene.add(SUG);
 const LOAF=new THREE.Group();{const l=new THREE.Mesh(new THREE.SphereGeometry(.6,24,14),M(0xd9953a,0x7a4a10,.25));l.scale.set(1.3,.75,.8);LOAF.add(l);
  const cut=new THREE.Mesh(new THREE.CircleGeometry(.5,28),M(0xf6e2b0,0xf0d090,.3));cut.scale.set(1.2,.68,1);cut.position.z=.485;LOAF.add(cut);
  [[-.35,.1],[-.1,-.1],[.2,.12],[.4,-.05],[-.25,-.22],[.05,.28],[.3,.25],[-.45,-.05]].forEach(([x,y],k)=>{const h=new THREE.Mesh(new THREE.CircleGeometry(.05+.02*(k%3),12),new THREE.MeshBasicMaterial({color:0xa8793a}));h.position.set(x,y,.495);LOAF.add(h)})}
 LOAF.visible=false;scene.add(LOAF);
 window.BD={FISH,CAND,FLM,SCR,CUBES,CB,TBL,DGH,SP,YST,YC,SUG,SC,LOAF};
 const ov=document.createElement('div');ov.id='ov';ov.style.cssText='position:fixed;inset:0;z-index:9999;pointer-events:none';document.body.appendChild(ov);
 const css=document.createElement('style');css.textContent=`body.cap *:not(canvas):not(#ov):not(#ov *){visibility:hidden}`;document.head.appendChild(css);
 ov.innerHTML='<div id=oF style="position:absolute;inset:0;background:#fff;opacity:0"></div>';
}
"""

STEP = r"""o=>{const B=window.BD,S=B.SP,{camera,controls,skyGroup,renderer,scene}=window.__S;
 capHook(o.t+0.4);
 const W=window.__S;W.rc.visible=false;W.sgn.visible=false;W.tears.forEach(x=>x.visible=false);const C=W.getCit();(C.meshes||[]).forEach(m=>m.visible=false);(C.list||[]).forEach(p=>{if(p.sprite)p.sprite.visible=false;if(p.glow)p.glow.visible=false});
 for(const k of ['FISH','CAND','SCR','CUBES','TBL','DGH','LOAF']){const g=B[k],v=o.pr[k];if(!v){g.visible=false;continue}g.visible=true;g.position.set(v[0],v[1],v[2]);g.rotation.set(v[3],v[4],v[5]);g.scale.setScalar(Math.max(.001,v[6]))}
 B.FISH.userData.tail.rotation.y=Math.sin(o.t*14)*.5;B.FISH.userData.crown.visible=!!o.crown;
 B.TBL.userData.fish.userData.tail.rotation.y=Math.sin(o.t*10)*.35;
 B.FLM.forEach((f,i)=>{f.visible=o.flames>i;if(f.visible){const w=1+.15*Math.sin(o.t*20+i*2);f.scale.set(.8*w,1.6*w,.8*w)}});
 B.CB.forEach((c,i)=>{c.visible=o.cubes>i;const m=c.material;const pulse=o.lit?(.55+.35*Math.sin(o.t*12+i)):.2;m.emissiveIntensity=pulse;
  if(i==6&&o.gold){m.color.setHex(0xFFC24B);m.emissive.setHex(0xFFC24B);m.emissiveIntensity=.9;c.scale.setScalar(1.35+.1*Math.sin(o.t*14))}else{c.scale.setScalar(1)}});
 const dg=B.DGH.userData.dough;dg.scale.set(o.dough,o.dough*.95,o.dough);dg.position.y=-.02+Math.max(0,(o.dough-1))*.25;
 B.DGH.children.forEach(c=>{if(c.userData.i!==undefined){c.visible=!!o.bub;c.position.y=.3+((o.t*1.4+c.userData.i*.37)%1)*.8*Math.min(1,Math.max(.4,o.dough-1));c.scale.setScalar(.6+.5*((o.t*1.4+c.userData.i*.37)%1))}});
 B.YST.visible=!!o.yst;if(o.yst){B.YC.forEach((g,i)=>{const a=o.t*3+i*.8;const r=.55+.12*Math.sin(o.t*2+i);g.position.set(Math.cos(a)*r,.6+Math.abs(Math.sin(o.t*6+i*1.7))*.25,Math.sin(a)*r*.6+.2);g.scale.setScalar(.8+.1*Math.sin(o.t*8+i))});B.YST.position.set(o.yp[0],o.yp[1],o.yp[2]);B.YST.scale.setScalar(o.yp[3])}
 B.SUG.visible=!!o.sug;if(o.sug){B.SC.forEach((c,i)=>{const k=((o.t*1.6+i/6)%1);c.position.set(-.6+i*.24,1.3-k*1.0,.2);c.rotation.set(o.t*3+i,o.t*2,0);c.scale.setScalar(k>.85?(1-k)/.15:1)});B.SUG.position.set(o.yp[0],o.yp[1],o.yp[2]);B.SUG.scale.setScalar(o.yp[3])}
 if(o.happy!=null)window.__S.setHappy(o.happy+0.4);
 if(!window.__F0)window.__F0=camera.fov;camera.fov=o.fov||window.__F0;camera.updateProjectionMatrix();
 camera.position.set(...o.cam);controls.target.set(...o.look);camera.lookAt(controls.target);skyGroup.position.copy(camera.position);
 document.getElementById('oF').style.opacity=o.flash;
 renderer.render(scene,camera)}"""

def lerp(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def ease(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)
def pop(k): return 0 if k <= 0 else (1 if k >= 1 else k * (1 + .45 * math.sin(k * math.pi)))
CAM0 = [0.45, 2.6, 15.0]; LK0 = [0.1, 2.5, 10.7]
T_YE, T_EAT, T_GAS, T_GL, T_GR, T_HO, T_Q2, T_SD, T_TZ = 1.54, 3.84, 5.07, 6.07, 8.32, 10.09, 12.14, 13.55, 14.77
HITS = [0.0, T_YE, T_EAT, T_GAS, T_GR, T_HO, T_Q2, T_SD, T_TZ]
BIG = {T_GR}
def plan(t):
    o = dict(t=t, pr={}, dough=1.0, bub=0, yst=0, sug=0, yp=[0, 0, 0, 1], happy=None, fov=None)
    def cam(t0, t1, c0, c1, l0, l1):
        k = ease((t - t0) / (t1 - t0)); sx = lambda v: [v[0] - 0.3] + list(v[1:]); o.update(cam=lerp(sx(c0), sx(c1), k), look=lerp(sx(l0), sx(l1), k))
    sh = lambda t0, t1, c0, c1, l0=LK0, l1=LK0: cam(t0, t1, c0, c1, l0, l1)
    P = [0.15, 1.85, 12.5]; S = .34
    pp = pop(min(1, (t + .2) / .5))
    if t < T_HO:
        d = 1.0 + .04 * math.sin(t * 5)
        if t >= T_GL: d = 1.0 + .5 * ease((t - T_GL) / 3.1)
        o['dough'] = d
        o['pr']['DGH'] = [P[0], P[1], P[2], .1, .2 * math.sin(t * 1.7), 0, S * pp]
        o['yp'] = [P[0], P[1], P[2], S]
        o['yst'] = 1 if T_YE <= t < T_GL + .3 else 0
        o['sug'] = 1 if T_EAT <= t < T_GL else 0
        o['bub'] = 1 if t >= T_GAS else 0
    elif t < T_Q2 + .1:
        k = ease((t - T_HO) / .3)
        o['pr']['LOAF'] = [P[0] - .1, P[1] + .22, P[2], .05, .25 * math.sin(t * 1.5), 0, .3 * pop(min(1, k))]
    else:
        k = ease((t - T_Q2) / .3)
        o['dough'] = 1.0 + .04 * math.sin(t * 5)
        o['pr']['DGH'] = [P[0], P[1], P[2], .1, .2 * math.sin(t * 1.7), 0, S * pop(min(1, k))]
    if t < T_YE: sh(0, T_YE, CAM0, [0.3, 2.55, 14.3])
    elif t < T_EAT: sh(T_YE, T_EAT, [0.3, 2.55, 14.3], [-0.45, 2.7, 14.8], LK0, [0.1, 2.6, 10.8])
    elif t < T_GAS: sh(T_EAT, T_GAS, [-0.45, 2.7, 14.8], [0.6, 2.5, 13.9], [0.1, 2.6, 10.8], [0.3, 2.45, 10.7])
    elif t < T_GL: sh(T_GAS, T_GL, [0.6, 2.5, 13.9], [0.2, 2.55, 14.6], [0.3, 2.45, 10.7], LK0)
    elif t < T_HO: sh(T_GL, T_HO, [0.2, 2.55, 14.6], [0.7, 2.7, 13.7], LK0, [0.2, 2.7, 10.7])
    elif t < T_Q2: sh(T_HO, T_Q2, [0.7, 2.7, 13.7], [0.0, 2.6, 14.4], [0.2, 2.7, 10.7], LK0)
    elif t < T_SD: sh(T_Q2, T_SD, [0.0, 2.6, 14.4], [0.8, 2.5, 13.9], LK0, [0.2, 2.5, 10.7])
    else: sh(T_SD, TOTAL, [0.8, 2.5, 13.9], CAM0, [0.2, 2.5, 10.7], LK0)
    o['happy'] = 1.5 if t > T_GR else (1.0 if t > T_YE else 0)
    return o

def routes(pg):
    pg.route('https://**', lambda r: r.abort())
    pg.route('https://cdnjs.cloudflare.com/**', lambda r: r.fulfill(path=f'{NM}/three/build/three.min.js', content_type='text/javascript'))
    pg.route('https://cdn.jsdelivr.net/npm/three@0.128.0/**', lambda r: r.fulfill(path=f'{NM}/three/examples/js/controls/OrbitControls.js', content_type='text/javascript'))
    pg.route('https://fonts.googleapis.com/**', lambda r: r.fulfill(body=FONTS, content_type='text/css'))
    pg.route('https://*.supabase.co/**', lambda r: r.fulfill(status=200, body='[]', content_type='application/json'))
    def loc(r):
        p = r.request.url.split('http://local/')[1].split('?')[0].split('#')[0]
        if p.startswith('__f/'): return r.fulfill(path=f'{NM}/@fontsource/heebo/files/{p[4:]}')
        if p in ('', 'index.html'):
            h = open(f'{R}/index.html').read()
            h = h.replace('window.capHook = function(t){', 'window.__S={scene,camera,controls,SPOT,skyGroup,renderer,applyTime,setHappy:v=>{happyStart=v},rc:rainCloud,sgn:signMesh,tears,getCit:()=>cit};\nwindow.capHook = function(t){', 1)
            return r.fulfill(body=h, content_type='text/html')
        f = f'{R}/{p}'
        return r.fulfill(path=f) if os.path.isfile(f) else r.fulfill(status=404, body='')
    pg.route('http://local/**', loc)

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=float(os.environ.get('DSF','2'))); routes(pg)
        pg.add_init_script(("window.SHADOWS_OFF=true;" if os.environ.get("NOSH") else "")+"window.CAP=true;Math.random=(()=>{let s=4242;return()=>{s=(s*16807)%2147483647;return(s-1)/2147483646}})();")
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://local/index.html?cap=1'); pg.wait_for_timeout(5000)
        pg.evaluate("try{window.__S.applyTime(12.5)}catch(e){};if(window.SHADOWS_OFF)window.__S.renderer.shadowMap.enabled=false;0")
        pg.evaluate(EXTRA + ";0")
        pg.evaluate("window.requestAnimationFrame=()=>0;0"); pg.wait_for_timeout(500)
        if os.environ.get('NOTEXT'): pg.add_style_tag(content='#ov>div:not(#oF):not(#oD):not(#oV){display:none!important}')
        n = int(os.environ.get('MAXF') or round(TOTAL * FPS))
        idxs = [int(float(x)*FPS) for x in os.environ['TEST'].split(',')] if os.environ.get('TEST') else range(n)
        for i in idxs:
            if os.environ.get('TEST'): pass
            elif i % SAMPLE: continue
            if os.environ.get('RANGE'):
                _a,_b=map(float,os.environ['RANGE'].split(','))
                if not (_a <= i / FPS < _b): continue
            t = i / FPS
            o = plan(t)
            h = max([z for z in HITS if z <= t], default=-9); dt = t - h
            kick = math.exp(-dt * (5 if h in BIG else 9)) if dt < .4 else 0
            o.update(flash=kick * (.3 if h in BIG else 0))
            import time as _t; _a=_t.time(); pg.evaluate(STEP, o); _b=_t.time()
            pg.screenshot(path=f'{OUT}/f{i:04d}.jpg', type='jpeg', quality=90, timeout=240000)
            if os.environ.get('MAXF'): print('eval %.1f shot %.1f'%(_b-_a,_t.time()-_b), flush=True)
        print('images', n, 'erreurs', errs[:5]); b.close()

main()
