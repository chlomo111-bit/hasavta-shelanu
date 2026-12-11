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
    return im.crop((min(xs)+14,min(ys)+14,max(xs)-14,max(ys)-14))
BOXH={'ruche':355,'noise':375}
def draw_c(d,txt,y,sz,fill,maxw=940):
    while True:
        f=font(sz);bb=d.textbbox((0,0),txt,font=f,direction='rtl')
        if bb[2]-bb[0]<=maxw: break
        sz-=4
    f=font(sz);bb=d.textbbox((0,0),txt,font=f,direction='rtl');w=bb[2]-bb[0]
    d.text((W/2-w/2-bb[0],y),txt,font=f,fill=fill,direction='rtl',stroke_width=max(4,sz//14),stroke_fill=(20,18,36))
# layout D (11.12): big "שבת שלום" on top, card in the middle, teaser line below; vertical gradient + glow
S=[('hash','🕯️','שבת שלום','לשכנים ולכל הבניין','ביום ראשון: למה המזגן מטפטף?',(40,80,110),(10,22,44)),
('ruche','🕯️','שבת שלום','מכל הקבוצה','ביום ראשון: חידה חדשה בקבוצה',(40,110,80),(8,32,30)),
('bateau','🕯️','שבת שלום','מכל הספינה','ביום ראשון: למה הים מלוח?',(20,100,120),(6,26,66)),
('noise','🕯️','שבת שלום','מכל הבמה','ביום ראשון: חידת צליל חדשה',(110,50,130),(22,12,56)),
('savta','🕯️','שבת שלום','מסבתא מזל, עם חיבוק','ביום ראשון: למה בוכים מבצל?',(170,110,40),(56,28,22))]
for k,_,l1,l2,tz,c1,c2 in S:
    card=card_of(f'media/2026-12-05/stories/story_{k}.jpg')
    hh=BOXH.get(k,470);card=card.crop((0,0,card.width,int(card.width*hh/830)-6))
    bg=Image.new('RGB',(W,H));dd=ImageDraw.Draw(bg)
    for y in range(H):
        t=y/H;dd.line([(0,y),(W,y)],fill=tuple(int(c2[i]*(1-t)+c1[i]*t) for i in range(3)))
    glow=Image.new('RGB',(W,H),(0,0,0));gd=ImageDraw.Draw(glow)
    gd.ellipse([100,480,980,1380],fill=tuple(min(255,c+70) for c in c1))
    glow=glow.filter(ImageFilter.GaussianBlur(170))
    bg=Image.blend(bg,Image.composite(glow,bg,glow.convert('L')),0.6)
    d=ImageDraw.Draw(bg)
    draw_c(d,l1,460,190,(255,255,255))
    draw_c(d,l2,700,70,GOLD)
    cw=760;ch=int(cw*card.height/card.width);card=card.resize((cw,ch))
    cy=860
    m=Image.new('L',(cw,ch),0);ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],48,fill=255)
    fr=Image.new('RGB',(cw+28,ch+28),GOLD);fm=Image.new('L',(cw+28,ch+28),0)
    ImageDraw.Draw(fm).rounded_rectangle([0,0,cw+27,ch+27],60,fill=255)
    bg.paste(fr,((W-cw-28)//2,cy-14),fm);bg.paste(card,((W-cw)//2,cy),m)
    ty=cy+ch+80
    draw_c(d,tz,ty,66,GOLD)
    bg.save(f'media/2026-12-11/stories/story_{k}.jpg',quality=92)
    print(k,ch,ty+80)
