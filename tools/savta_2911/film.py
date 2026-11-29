"""סבתא מזל – Hanouka ép.4 29.11 « למה קוראים להם מכבים ? » (base reel_sveder_1711) [ancien : reel 17.11 « תלבש סוודר! » : gros plan, un pull qui vole vers elle, puis tour de pulls géante.
Usage : NOTEXT=1 DSF=1.2 NOSH=1 python3 tools/savta_2911/film.py <node_modules> <dossier> 2"""
import sys, os, math
from playwright.sync_api import sync_playwright
NM, OUT = sys.argv[1], sys.argv[2]; SAMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 1
R = '/home/claude/hasavta-shelanu'; FPS = 30; TOTAL = 20.8
os.makedirs(OUT, exist_ok=True)
FONTS = ''.join(f"@font-face{{font-family:Heebo;src:url(http://local/__f/heebo-{s}-{w}-normal.woff2);font-weight:{w}}}" for s in ('hebrew', 'latin') for w in (400, 800, 900))

EXTRA = r"""
{const {scene,camera,controls,SPOT,skyGroup,renderer}=window.__S;const SP=SPOT.clone();
 const M=(c,e,ei)=>new THREE.MeshStandardMaterial({color:c,roughness:.45,metalness:.25,emissive:e||0,emissiveIntensity:ei||.1});
 const GOLD=M(0xf0b429,0xb07a00,.35), RED=M(0xd8392b,0x5a0c00,.25), WOOD=M(0x8a5a2b,0x2a1500,.1), STEEL=M(0xb8c2cc,0x445566,.2);
 // bouclier doré (disque face caméra, anneau rouge, bossage)
 const SHD=new THREE.Group();{const d=new THREE.Mesh(new THREE.CylinderGeometry(.8,.8,.12,36),GOLD);d.rotation.x=Math.PI/2;SHD.add(d);
  const r=new THREE.Mesh(new THREE.TorusGeometry(.62,.07,10,36),RED);r.position.z=.07;SHD.add(r);
  const bo=new THREE.Mesh(new THREE.SphereGeometry(.2,16,12),STEEL);bo.position.z=.1;SHD.add(bo);
  const st=new THREE.Mesh(new THREE.BoxGeometry(.13,1.0,.05),RED);st.position.z=.08;SHD.add(st);const st2=st.clone();st2.rotation.z=Math.PI/2;SHD.add(st2)}
 SHD.visible=false;scene.add(SHD);
 // marteau
 const HAM=new THREE.Group();{const h=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,1.5,12),WOOD);h.position.y=-.2;HAM.add(h);
  const hd=new THREE.Mesh(new THREE.BoxGeometry(.95,.5,.5),STEEL);hd.position.y=.62;HAM.add(hd);
  const bd=new THREE.Mesh(new THREE.BoxGeometry(1.0,.1,.55),GOLD);bd.position.y=.62;HAM.add(bd)}
 HAM.visible=false;scene.add(HAM);
 // couronne du roi
 const CRN=new THREE.Group();{const b=new THREE.Mesh(new THREE.CylinderGeometry(.6,.5,.4,24,1,true),GOLD);b.material=b.material.clone();b.material.side=THREE.DoubleSide;CRN.add(b);
  for(let i=0;i<6;i++){const a=i/6*Math.PI*2;const c=new THREE.Mesh(new THREE.ConeGeometry(.12,.4,8),GOLD);c.position.set(Math.cos(a)*.56,.35,Math.sin(a)*.56);CRN.add(c);
   const j=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),RED);j.position.set(Math.cos(a)*.56,.58,Math.sin(a)*.56);CRN.add(j)}}
 CRN.visible=false;scene.add(CRN);
 // panneau « interdit »
 const BAN=new THREE.Group();{const r=new THREE.Mesh(new THREE.TorusGeometry(.75,.11,12,40),RED);BAN.add(r);const b=new THREE.Mesh(new THREE.BoxGeometry(1.5,.18,.1),RED);b.rotation.z=Math.PI/4;BAN.add(b)}
 BAN.visible=false;scene.add(BAN);
 // hanoukia
 const MEN=new THREE.Group();const FL=[];
 {const bs=new THREE.Mesh(new THREE.BoxGeometry(1.7,.1,.34),GOLD);bs.position.y=.05;MEN.add(bs);
 const st=new THREE.Mesh(new THREE.CylinderGeometry(.07,.1,.34,10),GOLD);st.position.y=.22;MEN.add(st);
 for(let i=0;i<9;i++){const x=-.77+i*.1925;const c=new THREE.Mesh(new THREE.CylinderGeometry(.032,.032,i==4?.4:.28,8),M(i==4?0x3fa7ff:0xffffff,0xffffff,.3));c.position.set(x,(i==4?.46:.34),0);MEN.add(c);
  const f=new THREE.Mesh(new THREE.SphereGeometry(.058,10,8),new THREE.MeshBasicMaterial({color:0xffb020}));f.scale.set(.8,1.5,.8);f.position.set(x,(i==4?.72:.58),0);f.visible=false;MEN.add(f);FL.push(f)}}
 MEN.visible=false;scene.add(MEN);
 window.BD={SHD,HAM,CRN,BAN,MEN,FL,SP};
 const ov=document.createElement('div');ov.id='ov';ov.style.cssText='position:fixed;inset:0;z-index:9999;pointer-events:none';document.body.appendChild(ov);
 const css=document.createElement('style');css.textContent=`body.cap *:not(canvas):not(#ov):not(#ov *){visibility:hidden}`;document.head.appendChild(css);
 ov.innerHTML='<div id=oF style="position:absolute;inset:0;background:#fff;opacity:0"></div>';
}
"""

STEP = r"""o=>{const B=window.BD,S=B.SP,{camera,controls,skyGroup,renderer,scene}=window.__S;
 capHook(o.t+0.4);
 const W=window.__S;W.rc.visible=false;W.sgn.visible=false;W.tears.forEach(x=>x.visible=false);const C=W.getCit();(C.meshes||[]).forEach(m=>m.visible=false);(C.list||[]).forEach(p=>{if(p.sprite)p.sprite.visible=false;if(p.glow)p.glow.visible=false});
 for(const k of ['SHD','HAM','CRN','BAN','MEN']){const g=B[k],v=o.pr[k];if(!v){g.visible=false;continue}g.visible=true;g.position.set(v[0],v[1],v[2]);g.rotation.set(v[3],v[4],v[5]);g.scale.setScalar(Math.max(.001,v[6]))}
 B.FL.forEach((f,i)=>{f.visible=o.pr.MEN&&o.flames>i;if(f.visible){const w=1+.15*Math.sin(o.t*20+i*2);f.scale.set(.8*w,1.5*w,.8*w)}});
 if(o.happy!=null)window.__S.setHappy(o.happy+0.4);
 if(!window.__F0)window.__F0=camera.fov;camera.fov=o.fov||window.__F0;camera.updateProjectionMatrix();
 camera.position.set(...o.cam);controls.target.set(...o.look);camera.lookAt(controls.target);skyGroup.position.copy(camera.position);
 document.getElementById('oF').style.opacity=o.flash;
 renderer.render(scene,camera)}"""

def lerp(a, b, k): return [x + (y - x) * k for x, y in zip(a, b)]
def ease(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)
def pop(k): return 0 if k <= 0 else (1 if k >= 1 else k * (1 + .45 * math.sin(k * math.PI)) if False else k * (1 + .45 * math.sin(k * math.pi)))
import json as _j
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut import m as MM, seg_start as SS
Tm = {i: SS(i) for i in range(15)}
CAM0 = [0.45, 2.6, 15.0]; LK0 = [0.1, 2.5, 10.7]
HITS = [0.0, round(MM(7.38),2), round(MM(12.88),2), round(MM(14.38),2), round(MM(17.62),2), round(MM(21.14),2), round(MM(25.72),2)]
BIG = {HITS[1], HITS[4]}
def plan(t):
    o = dict(t=t, pr={}, flames=0, happy=None, fov=None)
    def cam(t0, t1, c0, c1, l0, l1):
        k = ease((t - t0) / (t1 - t0)); sx = lambda v: [v[0] - 0.3] + list(v[1:]); o.update(cam=lerp(sx(c0), sx(c1), k), look=lerp(sx(l0), sx(l1), k))
    sh = lambda t0, t1, c0, c1, l0=LK0, l1=LK0: cam(t0, t1, c0, c1, l0, l1)
    HIDE = None
    # bouclier : vole vers elle dès l'image 0, reste à sa droite, quitte à 1,25 s
    if t < Tm[1] + .3:
        kf = ease((t + .3) / 1.1)
        o['pr']['SHD'] = lerp([1.5, 3.4, 13.6], [0.3, 2.15, 12.4], kf) + [0.1, -0.5 * (1 - kf) + .15 * math.sin(t * 3), 0.4 * (1 - kf)] + [.45]
    # couronne du roi (« מלך זר ») et panneau interdit (« אסר על המסורת »), tombe à « לא »
    tK = Tm[2] - .2
    if tK <= t < Tm[4] + .3:
        kk = ease((t - tK) / .5)
        o['pr']['CRN'] = [-0.8, 3.0 + (1 - kk) * 1.4, 12.4, 0.25, t * 2.2, 0.05] + [.55 * pop(min(1, (t - tK) / .5))]
        tB = Tm[2] + .9
        if t >= tB:
            fall = max(0, t - (Tm[3] + 1.25))
            o['pr']['BAN'] = [0.3, 2.3 - fall * 2.6, 12.3, 0, 0, .05 * math.sin(t * 8)] + [.5 * pop(min(1, (t - tB) / .35)) * (1 - ease(fall / .4))]
        if t >= Tm[4] - .25: o['pr']['CRN'][6] *= max(0.001, 1 - ease((t - (Tm[4] - .25)) / .5))
    # יהודה prend le commandement : le bouclier revient, grand, au centre-droit
    if Tm[4] + .1 <= t < Tm[10]:
        k = ease((t - Tm[4]) / .6); sc = .5 + .1 * ease((t - Tm[5]) / 1.5)
        o['pr']['SHD'] = lerp([1.5, 3.8, 12.4], [0.8, 2.05, 11.9], k) + [0.05, .25 * math.sin(t * 2.2), 0.1] + [sc]
    # surprise : le bouclier tremble (on ne sait pas), puis le marteau tombe à « פטיש »
    if Tm[7] <= t < Tm[10]:
        o['pr']['SHD'][3:6] = [0.05, .6 * math.sin(t * 5), .15 * math.sin(t * 7)]
    if t >= Tm[9] - .05:
        dt = t - (Tm[9] + .0); y = 1.95 + max(0, 1.6 - dt * 6) ** 1.0 + abs(math.sin(dt * 9)) * .25 * math.exp(-dt * 3) * (1 if dt > .27 else 0)
        o['pr']['HAM'] = [-0.85, y, 12.3, 0.1, 0.3 * math.sin(t * 2), -.5 + .04 * math.sin(t * 4)] + [.7]
        if t < Tm[9] + 2.0: pass
    if Tm[10] <= t:
        if 'SHD' in o['pr'] and t > Tm[10]: del o['pr']['SHD']
    # hanoukia : apparaît à « שלחו לסבתא שלכם », shamash allumé
    if t >= Tm[12] - .1:
        k = ease((t - (Tm[12] - .1)) / .45)
        o['pr']['MEN'] = [0.4, 1.75 + (1 - k) * .8, 12.5, 0, 0.12 * math.sin(t * 1.5), 0] + [.62 * pop(min(1, k))]
        o['flames'] = 1 if t < Tm[13] else 2 if t < Tm[13] + .4 else 3
        if t >= Tm[13] + .8: o['flames'] = 4
        if t >= Tm[13] + 1.2: o['flames'] = 5
    if 'HAM' in o['pr'] and t >= Tm[12] - .1: o['pr']['HAM'][0] = -0.85 - ease((t - (Tm[12] - .1)) / .4) * 1.5
    # caméra : plans serrés sur סבתא, toujours en mouvement ; boucle : retour au plan d'ouverture
    if t < Tm[2]: sh(0, Tm[2], CAM0, [0.3, 2.55, 14.3])
    elif t < Tm[4]: sh(Tm[2], Tm[4], [0.3, 2.55, 14.3], [-0.45, 2.7, 14.8], LK0, [0.1, 2.6, 10.8])
    elif t < Tm[7]: sh(Tm[4], Tm[7], [-0.45, 2.7, 14.8], [0.6, 2.5, 13.9], [0.1, 2.6, 10.8], [0.3, 2.45, 10.7])
    elif t < Tm[9]: sh(Tm[7], Tm[9], [0.6, 2.5, 13.9], [0.2, 2.55, 14.6], [0.3, 2.45, 10.7], LK0)
    elif t < Tm[12]: sh(Tm[9], Tm[12], [0.2, 2.55, 14.6], [0.7, 2.6, 13.7], LK0, [0.2, 2.5, 10.7])
    elif t < Tm[14]: sh(Tm[12], Tm[14], [0.7, 2.6, 13.7], [0.9, 2.55, 14.6], [0.2, 2.5, 10.7], LK0)
    else: sh(Tm[14], TOTAL, [0.9, 2.55, 14.6], CAM0, LK0, LK0)
    o['happy'] = 1.5 if t > Tm[9] else (1.0 if t > Tm[4] else 0)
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
