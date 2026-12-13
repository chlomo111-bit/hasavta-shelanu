"""סבתא מזל – 10.12 « למה בוכים מבצל ? » (base reel_sveder_1711 / savta_2911) : poisson qui vole vers elle, bougies de Shabbat, rouleau du Talmud, cubes 4+3=7, table, pâte qui gonfle.
Usage : NOTEXT=1 DSF=1.2 NOSH=1 python3 tools/savta_1312/film.py <node_modules> <dossier> 3"""
import sys, os, math
from playwright.sync_api import sync_playwright
NM, OUT = sys.argv[1], sys.argv[2]; SAMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 1
R = '/home/claude/hasavta-shelanu'; import json; AMP = json.load(open(R+'/tools/savta_1312/amp.json')); FPS = 30; TOTAL = 16.4
os.makedirs(OUT, exist_ok=True)
FONTS = ''.join(f"@font-face{{font-family:Heebo;src:url(http://local/__f/heebo-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('hebrew', 'latin') for w in (400, 800, 900))

EXTRA = r"""
{const {scene,camera,controls,SPOT,skyGroup,renderer}=window.__S;
 const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.55,metalness:.05,emissive:e||0,emissiveIntensity:ei||.15});
 const BK=new THREE.MeshBasicMaterial({color:0x111111});
 function face(g,y,z,sc){const e1=new THREE.Mesh(new THREE.SphereGeometry(.1*sc,12,10),M(0xffffff,0xffffff,.5));e1.position.set(-.17*sc,y,z);g.add(e1);const e2=e1.clone();e2.position.x=.17*sc;g.add(e2);
  const p1=new THREE.Mesh(new THREE.SphereGeometry(.05*sc,8,6),BK);p1.position.set(-.17*sc,y,z+.07*sc);g.add(p1);const p2=p1.clone();p2.position.x=.17*sc;g.add(p2);
  const sm=new THREE.Mesh(new THREE.TorusGeometry(.09*sc,.02*sc,6,14,Math.PI),new THREE.MeshBasicMaterial({color:0x6a2b00}));sm.position.set(0,y-.14*sc,z+.02*sc);sm.rotation.z=Math.PI;g.add(sm)}
 const ON=new THREE.Group();{const sk=new THREE.Mesh(new THREE.SphereGeometry(.5,30,22),M(0xd9953a,0x7a4a10,.28));sk.scale.set(1,.9,1);ON.add(sk);
  const tp=new THREE.Mesh(new THREE.ConeGeometry(.13,.3,12),M(0xc4812a,0x6a3a00,.25));tp.position.y=.5;ON.add(tp);
  const rt=new THREE.Mesh(new THREE.CylinderGeometry(.07,.1,.07,10),M(0xf2e2b8,0xa89a70,.3));rt.position.y=-.44;ON.add(rt);face(ON,.06,.46,1)}
 ON.visible=false;scene.add(ON);
 function half(side){const g=new THREE.Group();const h=new THREE.Mesh(new THREE.SphereGeometry(.5,30,16,0,Math.PI),M(0xd9953a,0x7a4a10,.28));h.material.side=THREE.DoubleSide;h.scale.set(1,.9,1);g.add(h);
  const cols=[0xfff3d2,0xf0c878,0xfff3d2,0xf0c878,0xfff3d2];
  const disc=new THREE.Mesh(new THREE.CircleGeometry(.5,36),new THREE.MeshBasicMaterial({color:0xfff3d2}));disc.scale.set(1,.9,1);disc.rotation.y=Math.PI;disc.position.z=-.001;g.add(disc);
  for(let i=1;i<5;i++){const r=new THREE.Mesh(new THREE.RingGeometry(.5-i*.1,.5-i*.1+.03,36),new THREE.MeshBasicMaterial({color:0xd6a24a,side:THREE.DoubleSide}));r.scale.set(1,.9,1);r.rotation.y=Math.PI;r.position.z=-.003;g.add(r)}
  const w=new THREE.Group();w.add(g);g.rotation.y=side<0?Math.PI+.5:Math.PI-.5;return w}
 const HL=half(-1),HR=half(1);HL.visible=false;HR.visible=false;scene.add(HL);scene.add(HR);
 const KN=new THREE.Group();{const bl=new THREE.Mesh(new THREE.BoxGeometry(.9,.36,.03),M(0xd8dde2,0xffffff,.35));bl.position.x=-.45;KN.add(bl);const hd=new THREE.Mesh(new THREE.BoxGeometry(.4,.14,.07),M(0x5a3318,0x2a1500,.2));hd.position.x=.2;KN.add(hd)}
 KN.visible=false;scene.add(KN);
 const GAS=new THREE.Group(),GP=[];for(let i=0;i<12;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.03,10,8),new THREE.MeshBasicMaterial({color:0xcaff7a,transparent:true,opacity:.55}));GAS.add(m);GP.push(m)}GAS.visible=false;scene.add(GAS);
 const DA=new THREE.Group(),DP=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.035,8,6),new THREE.MeshBasicMaterial({color:i%2?0xffc24b:0x6fd0ff}));DA.add(m);DP.push(m)}DA.visible=false;scene.add(DA);
 const TR=new THREE.Group(),TP=[];for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.035,8,6),new THREE.MeshBasicMaterial({color:0x6fd0ff}));m.scale.set(.8,1.5,.8);TR.add(m);TP.push(m)}TR.visible=false;scene.add(TR);
 const AP=new THREE.Group();{const b=new THREE.Mesh(new THREE.SphereGeometry(.5,28,20),M(0xe03a2e,0xa01008,.3));b.scale.set(1,.92,1);AP.add(b);
  const st=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,.2,8),M(0x5a3318,0x2a1500,.2));st.position.y=.5;AP.add(st);
  const lf=new THREE.Mesh(new THREE.SphereGeometry(.12,10,8),M(0x4caf50,0x2a7a30,.3));lf.scale.set(1.4,.4,.8);lf.position.set(.14,.55,0);lf.rotation.z=.4;AP.add(lf);face(AP,.05,.46,1)}
 AP.visible=false;scene.add(AP);
 window.BD={ON,HL,HR,KN,GAS,GP,DA,DP,TR,TP,AP};
 const ov=document.createElement('div');ov.id='ov';ov.style.cssText='position:fixed;inset:0;z-index:9999;pointer-events:none';document.body.appendChild(ov);
 const css=document.createElement('style');css.textContent=`body.cap *:not(canvas):not(#ov):not(#ov *){visibility:hidden}`;document.head.appendChild(css);
 ov.innerHTML='<div id=oF style="position:absolute;inset:0;background:#fff;opacity:0"></div>';
}
"""

STEP = r"""o=>{const B=window.BD,{camera,controls,skyGroup,renderer,scene}=window.__S;
 capHook(o.t+0.4);
 const W=window.__S;W.rc.visible=false;W.sgn.visible=false;W.tears.forEach(x=>x.visible=false);const C=W.getCit();(C.meshes||[]).forEach(m=>m.visible=false);(C.list||[]).forEach(p=>{if(p.sprite)p.sprite.visible=false;if(p.glow)p.glow.visible=false});
 for(const k of ['ON','HL','HR','KN','AP']){const g=B[k],v=o.pr[k];if(!v){g.visible=false;continue}g.visible=true;g.position.set(v[0],v[1],v[2]);g.rotation.set(v[3],v[4],v[5]);g.scale.setScalar(Math.max(.001,v[6]))}
 const lp=(a,b,k)=>a+(b-a)*k;
 B.GAS.visible=!!o.gas;if(o.gas){const P=o.P,E=o.E;B.GP.forEach((m,i)=>{const k=Math.min(1,Math.max(0,(o.t-o.gas-i*.07)/1.1));m.visible=k>0&&k<1;const e=k*k*(3-2*k);m.position.set(lp(P[0],E[0],e)+Math.sin(o.t*6+i*1.3)*.07*(1-e),lp(P[1]+.1,E[1],e)+Math.sin(o.t*4+i)*.03,lp(P[2],E[2],e));m.scale.setScalar(.6+.7*Math.sin(Math.PI*k))})}
 B.DA.visible=!!o.dots;if(o.dots){const P=o.P;B.DP.forEach((m,i)=>{const k=Math.min(1,Math.max(0,(o.t-o.dots)/.9));const e=k*k*(3-2*k);const a=i*.63+.4,s=(i%2?1:-1);m.position.set(lp(P[0]+s*.42,P[0]+s*.03,e),lp(P[1]+Math.sin(a)*.22,P[1]+.02,e),lp(P[2]+.06,P[2]+.1,e));m.scale.setScalar(.9+.5*Math.sin(o.t*10+i))})}
 B.TR.visible=!!o.tear;if(o.tear){const E=o.E;B.TP.forEach((m,i)=>{const s=i%2?1:-1;const k=((o.t*1.2+Math.floor(i/2)*.27)%1);m.position.set(E[0]+s*.1,E[1]-.03-k*.28,E[2]+.04);m.scale.set(.8,1.5,.8);m.visible=o.t>o.tear})}
 if(o.happy!=null)window.__S.setHappy(o.happy+0.4);
 if(!window.__F0)window.__F0=camera.fov;camera.fov=o.fov||window.__F0;camera.updateProjectionMatrix();
 camera.position.set(...o.cam);controls.target.set(...o.look);camera.lookAt(controls.target);skyGroup.position.copy(camera.position);
 document.getElementById('oF').style.opacity=o.flash;
 renderer.render(scene,camera)}"""

def lerp(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def ease(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)
def pop(k): return 0 if k <= 0 else (1 if k >= 1 else k * (1 + .45 * math.sin(k * math.pi)))
CAM0 = [0.45, 2.6, 15.0]; LK0 = [0.1, 2.5, 10.7]
T_CUT, T_SPLIT, T_MEET, T_GAS, T_TEAR, T_SEND, T_APPLE = 4.5, 5.2, 7.0, 7.32, 9.11, 12.65, 14.85
HITS = [0.0, 1.67, 2.9, T_CUT, T_SPLIT, T_MEET, T_GAS, T_TEAR, 10.15, 11.17, T_SEND, 14.21, T_APPLE]
BIG = {T_CUT, T_TEAR}
P = [-0.05, 1.78, 12.4]; S = .40; EYE = [0.1, 2.5, 10.95]
def plan(t):
    o = dict(t=t, pr={}, happy=None, fov=None, gas=0, dots=0, tear=0, P=P, E=EYE)
    def cam(t0, t1, c0, c1, l0, l1):
        k = ease((t - t0) / (t1 - t0)); sx = lambda v: [v[0] - 0.3] + list(v[1:]); o.update(cam=lerp(sx(c0), sx(c1), k), look=lerp(sx(l0), sx(l1), k))
    sh = lambda t0, t1, c0, c1, l0=LK0, l1=LK0: cam(t0, t1, c0, c1, l0, l1)
    pp = pop(min(1, (t + .2) / .5))
    if t < T_CUT + .12:
        o['pr']['ON'] = [P[0], P[1] + .03 * math.sin(t * 4), P[2], .05, .5 * math.sin(t * 1.4), .06 * math.sin(t * 3), S * pp]
    if T_CUT - .35 <= t < T_SPLIT + .9:
        k = ease((t - (T_CUT - .35)) / .35)
        kr = ease((t - (T_CUT + .12)) / .5)
        o['pr']['KN'] = [P[0] + .1 + kr * .8, P[1] + .7 * (1 - k) + (-.02 if t > T_CUT else 0), P[2] + .25, 0, 0, -1.45 + .5 * kr, S * 1.1]
    if t >= T_CUT:
        k = ease((t - T_CUT) / (T_SPLIT - T_CUT + .3))
        w = 1 if t < T_SEND - .3 else max(0, 1 - ease((t - (T_SEND - .3)) / .3))
        sp = .2 * k
        o['pr']['HL'] = [P[0] - sp, P[1], P[2], 0, 0, 0, S * .78 * w * pop(min(1, (t - T_CUT) / .15 + 1))]
        o['pr']['HR'] = [P[0] + sp, P[1], P[2], 0, 0, 0, S * .78 * w * pop(min(1, (t - T_CUT) / .15 + 1))]
    if T_SPLIT <= t < T_GAS + .2: o['dots'] = T_SPLIT + 1.0 if t < T_MEET else 0
    if T_MEET - .9 <= t < T_MEET + .15: o['dots'] = T_MEET - .9
    if t >= T_GAS and t < T_TEAR + 1.5: o['gas'] = T_GAS
    if t >= T_TEAR and t < T_SEND: o['tear'] = T_TEAR
    if t >= T_APPLE:
        o['pr']['AP'] = [P[0], P[1], P[2], .05, .3 * math.sin(t * 1.5), 0, S * pop(min(1, (t - T_APPLE) / .4))]
    if t < 1.67: sh(0, 1.67, [0.2, 2.5, 14.6], [0.3, 2.45, 14.6])
    elif t < T_CUT: sh(1.67, T_CUT, [0.3, 2.45, 14.6], [-0.1, 2.5, 14.5], LK0, [0.0, 2.2, 11.5])
    elif t < T_GAS: sh(T_CUT, T_GAS, [-0.1, 2.5, 14.5], [0.3, 2.45, 14.4], [0.0, 2.2, 11.5], [0.1, 2.3, 11.2])
    elif t < T_TEAR: sh(T_GAS, T_TEAR, [0.3, 2.45, 14.4], [0.1, 2.55, 13.8], [0.1, 2.3, 11.2], [0.1, 2.45, 10.9])
    elif t < T_SEND: sh(T_TEAR, T_SEND, [0.1, 2.55, 13.8], [0.3, 2.5, 14.3], [0.1, 2.45, 10.9], LK0)
    elif t < T_APPLE: sh(T_SEND, T_APPLE, [0.3, 2.5, 14.3], [0.0, 2.5, 14.6], LK0, LK0)
    else: sh(T_APPLE, TOTAL, [0.0, 2.5, 14.6], [0.2, 2.5, 14.6], LK0, LK0)
    o['happy'] = 1.5 if (t > T_SEND or t < 1.6) else (0.5 if T_TEAR <= t < T_SEND else 1.0)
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
            o = plan(t); o['amp'] = AMP[min(len(AMP)-1, i)]
            h = max([z for z in HITS if z <= t], default=-9); dt = t - h
            kick = math.exp(-dt * (5 if h in BIG else 9)) if dt < .4 else 0
            o.update(flash=kick * (.3 if h in BIG else 0))
            import time as _t; _a=_t.time(); pg.evaluate(STEP, o); _b=_t.time()
            pg.screenshot(path=f'{OUT}/f{i:04d}.jpg', type='jpeg', quality=90, timeout=240000)
            if os.environ.get('MAXF'): print('eval %.1f shot %.1f'%(_b-_a,_t.time()-_b), flush=True)
        print('images', n, 'erreurs', errs[:5]); b.close()

main()
