"""השכנים 28.11 samedi soir, חלק 8 (grand épisode). Usage: python3 specs.py <dossier_clips> <points>"""
import json, sys, re
R=sys.argv[1]; PTS=int(sys.argv[2])
C={k:{'dir':f'{R}/{k}','fps':10} for k in ('wide','bar','top','end')}
ISO=lambda s: re.sub(r'\+(\d+)', r'<span dir=ltr style="unicode-bidi:isolate">+\1</span>', s)
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':ISO(h),'np':np}
big=lambda s,sz=66,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
L=lambda u:f'<span dir=ltr style="unicode-bidi:isolate">{u}</span>'
def TITLE(n,extra=''):
    return (f'<div class=box style="font:900 40px/1.15 H">הבניין הכי {Y("גבוה")} בעולם?</div><br>'
            f'<div class=pill style="margin-top:10px;background:#FFC24B;color:#140c04;font:900 25px/1.2 H">🏢 <span dir=ltr style="unicode-bidi:isolate">{n:,} / 10,000</span> דיירים</div>'
            f'<div style="margin-top:6px;font:900 16px H;opacity:.85">חלק 8 · הפרק הגדול</div>'+extra)
def BAR(sz=21,hl=''):
    return f'<div class=pill style="background:rgba(10,8,24,.84);color:#fff;font:900 {sz}px/1.35 H">{hl or "❤️ לייק +1 · 💬 תגובה +3"}'+('' if hl else '<br>🔖 שמירה +5 · 🚀 שיתוף +10')+'</div>'
def bubble(sender,txt,sz=40,col='#DCF8C6'):
    return (f'<div class=pill style="background:{col};color:#10230f;text-align:right;padding:10px 24px;box-shadow:0 6px 20px rgba(0,0,0,.5)">'
            f'<div style="font:900 22px H;color:#0a7d5a">{sender}</div><div style="font:900 {sz}px/1.15 H">{txt}</div></div>')
D=19.9
BAD='<div class=pill style="background:#FF8FB8;color:#2a0a18;font:900 24px/1.2 H;margin-bottom:8px">🏗️ הבילן של השבוע: 17 קומות נבנו!</div><br>'
SHARE='<br><div class=pill style="margin-top:8px;background:#C792EA;color:#1a0f2a;font:900 22px H">📩 שלחו לשכן שמזייף במקלחת</div>'
cuts=[0,4.64,9.88,15.45,D]
names=['wide','bar','top','end']
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,4.64,7.67,9.94,15.45],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':[O(0,D,'T',TITLE(PTS),1),
  # bandeau du bas : barème toute la vidéo (+ fin)
  O(0,15.45,'B',BAR(),1),O(15.45,D,'B',BAR()+SHARE,1),
  # un gros mot par seconde, calé sur la voix
  O(0.0,1.12,'M',big(f'{Y("הבניין")} הכי גבוה<br>בעולם! 🏢',58),1),
  O(1.12,1.75,'M',big(f'{Y("10,000")} 🏗️',84)),
  O(1.75,2.88,'M',big(f'{Y("1,707")}<br>דיירים!',76)),
  O(2.88,4.64,'M',big(f'{Y("17")} קומות<br>נבנו השבוע 🏗️',58)),
  O(4.64,6.09,'M',big(f'❤️ לייק =<br>{Y("חלון")} נדלק',58)),
  O(6.09,7.67,'M',big(f'💬 תגובה =<br>{Y("3")} חלונות',58)),
  O(7.67,9.88,'M',big(f'🚀 שיתוף =<br>קומה של {Y("10")}',58)),
  O(9.88,11.69,'M',big(f'הדיירים<br>{Y("האמיתיים")}:',60)),
  O(11.69,13.12,'M',bubble(L('@hillimoshe7'),'משהו שר במקלחת 🚿',44)),
  O(13.12,13.95,'M',bubble(L('@hayley645726'),'מה לא ריבים 😅',48,'#E1F5FE')),
  O(13.95,15.5,'M',bubble(L('@____alonii____'),'השכן עם הסיפורים המוזרים',38,'#FFF3C4')),
  O(15.5,17.4,'M',big(f'כתבו מה {Y("השכנים")}<br>שומעים מהדירה שלכם 👇',36,40)),
  O(17.4,18.8,'M',big(f'וכתבו את {Y("השם")}<br>שלכם ✍️',44,40)),
  O(18.8,D,'M',big(f'ואתם בפרק {Y("הבא!")} 🏆',44,40)),
  O(15.5,D,'T',TITLE(PTS,'<br><div class=pill style="margin-top:8px;background:rgba(10,8,24,.88);color:#fff;font:900 18px/1.4 H">🏆 5 התגובות הכי טובות נכנסות לפרק הבא<br>3 נכנסו · <span class=y>2 מקומות פנויים!</span></div>'),1)]}
json.dump(reel,open(f'{R}/reel.json','w'),ensure_ascii=False); print('ok')
