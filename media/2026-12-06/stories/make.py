from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/thenoise/tools/fonts/Heebo.ttf'
def font(sz):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([900])
    except Exception: pass
    return f
W,H=1080,1920
GOLD=(255,194,75)
def card_of(src):
    im=Image.open(src).convert('RGB'); px=im.load()
    xs=[];ys=[]
    for y in range(0,H,2):
        for x in range(0,W,2):
            if px[x,y]==GOLD: xs.append(x);ys.append(y)
    # gold frame bbox -> inner card
    x0,x1,y0,y1=min(xs)+14,max(xs)-14,min(ys)+14,max(ys)-14
    return im.crop((x0,y0,x1,y1))
BOXH={'ruche':355,'noise':375}

def draw_c(d,txt,y,sz,fill):
    while True:
        f=font(sz);bb=d.textbbox((0,0),txt,font=f,direction='rtl')
        if bb[2]-bb[0]<=940: break
        sz-=4
    f=font(sz);bb=d.textbbox((0,0),txt,font=f,direction='rtl');w=bb[2]-bb[0]
    d.text((W/2-w/2-bb[0],y),txt,font=f,fill=fill,direction='rtl',stroke_width=max(4,sz//14),stroke_fill=(20,18,36))
S=[('hash','מחר, בבניין','למה הצינורות','דופקים כשסוגרים ברז?',(120,58,36),(60,24,18)),
('ruche','מחר, מהכוורת','למה ציפורים לא','מתחשמלות על חוט חשמל?',(70,96,40),(24,44,22)),
('bateau','מחר, מהסיפון','למה ספינה ענקית','לא יכולה לפנות מהר?',(20,84,110),(8,30,60)),
('noise','מחר, מהבמה','למה האוזניים','נסתמות במטוס?',(100,30,60),(34,12,40)),
('savta','הערב, אצל סבתא','נר שלישי של חנוכה','ומחר בערב — נר רביעי',(120,66,20),(44,24,14))]
for k,top,l1,l2,c1,c2 in S:
    card=card_of(f'media/2026-12-05/stories/story_{k}.jpg')
    hh=BOXH.get(k,470);card=card.crop((0,0,card.width,int((card.width-0)*hh/830)-6))
    bg=Image.new('RGB',(W,H));dd=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H;dd.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    cw=860;ch=int(cw*card.height/card.width);card=card.resize((cw,ch))
    cy=(H-ch)//2+220
    m=Image.new('L',(cw,ch),0);ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],48,fill=255)
    fr=Image.new('RGB',(cw+28,ch+28),GOLD);fm=Image.new('L',(cw+28,ch+28),0)
    ImageDraw.Draw(fm).rounded_rectangle([0,0,cw+27,ch+27],60,fill=255)
    bg.paste(fr,((W-cw-28)//2,cy-14),fm);bg.paste(card,((W-cw)//2,cy),m)
    d=ImageDraw.Draw(bg)
    y0=300
    draw_c(d,top,y0,60,GOLD)
    draw_c(d,l1,y0+120,112,(255,255,255))
    draw_c(d,l2,y0+270,100,GOLD)
    bg.save(f'media/2026-12-06/stories/story_{k}.jpg',quality=92)
    print(k,card.size,ch)
