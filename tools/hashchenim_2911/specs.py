"""השכנים 29.11 : « איך המים מגיעים לקומה 17 ? » (chaîne de valeur). Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d','e']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=22.23
cuts=[0,3.6,6.2,9.3,15.8,D]
TITLE=f'<div class=box style="font:900 34px/1.15 H">איך {Y("המים")} מגיעים<br>לקומה {Y("17")}? 🚿</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 34px/1.15 H">איך {Y("המים")} מגיעים<br>לקומה {Y("17")}? 🚿</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 מחר: למה המעלית לא נופלת? 🛗</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 24px/1.25 H">📩 שלחו לשכן שגר בקומה הכי גבוהה</div>'
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,3.6,9.31,15.8],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(5)],
 'ov':[O(0,15.8,'T',TITLE,1),O(15.8,D,'T',END_T,1),
  O(0.0,1.1,'M',big(f'איך {Y("המים")}<br>מגיעים? 🚿',64),1),
  O(1.1,2.13,'M',big(f'לקומה {Y("17")}',72)),
  O(2.13,3.57,'M',big(f'בבניינים {Y("גבוהים")}',50)),
  O(3.57,4.88,'M',big(f'{Y("משאבה")} 🔧',72)),
  O(4.88,6.19,'M',big(f'מיכל {Y("על הגג")}',58)),
  O(6.19,7.98,'M',big(f'יורד {Y("לדירות")} 🚰',56)),
  O(7.98,9.31,'M',big(f'בכוח {Y("הכבידה")}!',58)),
  O(9.31,10.65,'M',big(f'{Y("הפתעה")}! 😮',72)),
  O(10.65,12.79,'M',big(f'הקומות {Y("העליונות")}',54)),
  O(12.79,13.91,'M',big(f'הלחץ {Y("חלש")}',68)),
  O(13.91,15.8,'M',big(f'עוד {Y("משאבה")}! 🔧',64)),
  O(15.8,18.28,'M',big(f'מי גר בקומה<br>{Y("הכי גבוהה")}?',46,40)),
  O(18.28,20.05,'M',big(f'{Y("שלחו")} לו! 📩',60,40)),
  O(18.28,D,'B',SEND,1),
  O(20.05,D,'M',big(f'מחר: למה {Y("המעלית")}<br>לא נופלת? 🛗',40,40))]}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
