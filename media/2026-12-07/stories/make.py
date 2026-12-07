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
# layout B: card on TOP, text BELOW, diagonal colour field + glow (different from 06.12)
S=[('hash','בקרוב, בבניין','למה הצינורות','דופקים כשסוגרים ברז?',(30,60,100),(12,20,50)),
('ruche','מחר, מהכוורת','למה ציפורים לא נופלות','מהענף כשהן ישנות?',(40,90,70),(10,34,40)),
('bateau','מחר, מהסיפון','למה הים','כחול?',(12,100,130),(6,24,70)),
('noise','מחר, מהבמה','למה יש הד','בהרים?',(90,40,110),(24,14,56)),
('savta','הערב, אצל סבתא','נר רביעי של חנוכה','ומחר בערב — נר חמישי',(150,70,30),(52,22,24))]
for k,top,l1,l2,c1,c2 in S:
    card=card_of(f'media/2026-12-05/stories/story_{k}.jpg')
    hh=BOXH.get(k,470);card=card.crop((0,0,card.width,int((card.width-0)*hh/830)-6))
    bg=Image.new('RGB',(W,H));dd=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H;dd.line([(0,y),(W,y)],fill=tuple(int(c2[i]*(1-t)+c1[i]*t) for i in range(3)))
    glow=Image.new('RGB',(W,H),(0,0,0));gd=ImageDraw.Draw(glow)
    gd.ellipse([140,360,940,1160],fill=tuple(min(255,c+60) for c in c1))
    glow=glow.filter(ImageFilter.GaussianBlur(160))
    bg=Image.blend(bg,Image.composite(glow,bg,glow.convert('L')),0.55)
    cw=800;ch=int(cw*card.height/card.width);card=card.resize((cw,ch))
    cy=490
    m=Image.new('L',(cw,ch),0);ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],48,fill=255)
    fr=Image.new('RGB',(cw+28,ch+28),GOLD);fm=Image.new('L',(cw+28,ch+28),0)
    ImageDraw.Draw(fm).rounded_rectangle([0,0,cw+27,ch+27],60,fill=255)
    bg.paste(fr,((W-cw-28)//2,cy-14),fm);bg.paste(card,((W-cw)//2,cy),m)
    d=ImageDraw.Draw(bg)
    y0=cy+ch+90
    draw_c(d,top,y0,58,GOLD)
    draw_c(d,l1,y0+110,104,(255,255,255))
    draw_c(d,l2,y0+250,96,GOLD)
    bg.save(f'media/2026-12-07/stories/story_{k}.jpg',quality=92)
    print(k,card.size,ch,y0+250+110)
