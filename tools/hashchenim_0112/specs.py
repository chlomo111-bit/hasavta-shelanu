"""השכנים 01.12 : « למה אין קומה 13 ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
N=lambda s:f'<span dir=ltr style="unicode-bidi:isolate">{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=17.9
cuts=[0,4.4,7.0,13.0,D]
TITLE=f'<div class=box style="font:900 34px/1.15 H">למה אין קומה<br>{Y(N("13"))}? 🏢</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 34px/1.15 H">למה אין קומה<br>{Y(N("13"))}? 🏢</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 מחר: למה האור נכבה בחדר המדרגות?</div>'
SEND=f'<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו למי שמפחד מהמספר {N("13")}</div>'
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,4.4,7.0,10.54],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':[O(0,15.7,'T',TITLE,1),O(15.7,D,'T',END_T,1),
  O(0.0,1.26,'M',big(f'למה אין קומה<br>{Y(N("13"))}? 🤔',58),1),
  O(1.26,1.96,'M',big(f'בהרבה {Y("בניינים")}',58)),
  O(1.96,2.66,'M',big(f'הכפתורים {Y("במעלית")}',54)),
  O(2.66,3.18,'M',big(f'{Y("קופצים")}',70)),
  O(3.18,3.64,'M',big(f'מ-{Y(N("12"))}',76)),
  O(3.64,4.62,'M',big(f'ישר ל-{Y(N("14"))}',72)),
  O(4.62,5.46,'M',big(f'{Y("הפתעה")}! 😮',72)),
  O(5.46,6.06,'M',big(f'הקומה {Y("קיימת")}',60)),
  O(6.06,7.1,'M',big(f'נקראת {Y(N("14"))}',70)),
  O(7.1,8.34,'M',big(f'במחקר מ-{Y(N("2024"))}',54)),
  O(8.34,9.26,'M',big(f'כ-{Y(N("620"))} בניינים',56)),
  O(9.26,10.54,'M',big(f'בניו {Y("יורק")} 🏙',60)),
  O(10.54,11.64,'M',big(f'רק {Y(N("13.5%"))}',72)),
  O(11.64,13.1,'M',big(f'דירה בקומה {Y(N("13"))}',54)),
  O(13.1,14.2,'M',big(f'באיזו {Y("קומה")}<br>אתם גרים?',52),1),
  O(14.2,15.7,'M',big(f'{Y("שלחו")} 📩',68,40)),
  O(14.2,D,'B',SEND,1),
  O(15.7,D,'M',big(f'מחר: למה האור<br>בחדר {Y("המדרגות")}<br>נכבה? 💡',40,40))]}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
