from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
F='/home/claude/thenoise/tools/fonts/Heebo.ttf'
def font(sz):
    f=ImageFont.truetype(F,sz)
    try: f.set_variation_by_axes([900])
    except Exception: pass
    return f
W,H=1080,1920
S=[('hash','story_hash','מחר בבוקר, בבניין','איך דוד שמש','מחמם מים?','מה שמסתתר על הגג',(34,28,70)),
('ruche','story_ruche','מהכוורת, ערב טוב','למה להקות זרזירים','לא מתנגשות?','סוד קטן באוויר',(26,60,86)),
('bateau','story_bateau','מהסיפון, ערב טוב','למה ספינה משאירה','פס לבן מאחוריה?','הקפטן כבר יודע',(14,48,92)),
('noise','story_noise','מהבמה, ערב טוב','למה שומעים','ים בצדפה?','המאסטרו מקשיב',(48,24,70)),
('savta','story_savta','ערב טוב, ילדים שלי','הערב נר שני','של חנוכה','סבתא מזל מדליקה איתכם',(70,40,22))]
def draw_c(d,txt,y,sz,fill,center=540):
    f=font(sz);bb=d.textbbox((0,0),txt,font=f,direction='rtl');w=bb[2]-bb[0]
    d.text((center-w/2-bb[0],y),txt,font=f,fill=fill,direction='rtl',stroke_width=max(4,sz//14),stroke_fill=(20,18,36))
for k,src,top,l1,l2,sub,col in S:
    im=Image.open(f'media/2026-12-04/stories/{src}.jpg').convert('RGB')
    box={'ruche':(125,1305,955,1660),'noise':(125,1280,955,1655)}.get(k,(125,1190,955,1660))
    card=im.crop(box)
    bg=Image.new('RGB',(W,H),col)
    px=bg.load()
    for y in range(H):
        t=y/H
        c=tuple(int(col[i]*(1-0.55*t)) for i in range(3))
        for x in range(0,W,1):
            pass
        ImageDraw.Draw(bg).line([(0,y),(W,y)],fill=c)
    # card top, framed
    cw=900;ch=int(cw*card.height/card.width)
    top0=(H-(ch+110+420+80))//2
    card=card.resize((cw,ch))
    m=Image.new('L',(cw,ch),0);ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],40,fill=255)
    fr=Image.new('RGB',(cw+24,ch+24),(255,194,75));fm=Image.new('L',(cw+24,ch+24),0)
    ImageDraw.Draw(fm).rounded_rectangle([0,0,cw+23,ch+23],52,fill=255)
    bg.paste(fr,(W//2-(cw+24)//2,top0-12),fm)
    bg.paste(card,(W//2-cw//2,top0),m)
    d=ImageDraw.Draw(bg)
    y0=top0+ch+110
    draw_c(d,top,y0,54,(255,194,75))
    draw_c(d,l1,y0+110,104,(255,255,255))
    draw_c(d,l2,y0+250,104,(255,194,75))
    draw_c(d,sub,y0+420,56,(255,255,255))
    bg.save(f'media/2026-12-05/stories/story_{k}.jpg',quality=92)
