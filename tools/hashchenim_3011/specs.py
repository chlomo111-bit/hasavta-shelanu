"""השכנים 30.11 : « למה המעלית לא נופלת ? » (chaîne de valeur). Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d','e']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=24.0
cuts=[0,4.5,8.3,11.1,17.6,D]
TITLE=f'<div class=box style="font:900 34px/1.15 H">למה {Y("המעלית")}<br>לא נופלת? 🛗</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 34px/1.15 H">למה {Y("המעלית")}<br>לא נופלת? 🛗</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 מחר: למה אין קומה 13?</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 24px/1.25 H">📩 שלחו למי שמפחד ממעליות</div>'
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,4.5,8.45,11.1],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(5)],
 'ov':[O(0,17.6,'T',TITLE,1),O(17.6,D,'T',END_T,1),
  O(0.0,1.5,'M',big(f'למה {Y("המעלית")}<br>לא נופלת? 🛗',60),1),
  O(1.5,2.7,'M',big(f'כמה {Y("כבלים")} 🪢',66)),
  O(2.7,3.45,'M',big(f'{Y("ארבעה")}',76)),
  O(3.45,4.5,'M',big(f'עד {Y("שמונה")}',72)),
  O(4.5,5.4,'M',big(f'כל {Y("כבל")}',72)),
  O(5.4,6.4,'M',big(f'לבד {Y("מחזיק")}! 💪',64)),
  O(6.4,7.3,'M',big(f'ואם {Y("התא")}',72)),
  O(7.3,8.45,'M',big(f'יורד {Y("מהר")}?! 😱',64)),
  O(8.45,9.3,'M',big(f'{Y("בלמי")}',76)),
  O(9.3,10.1,'M',big(f'{Y("בטיחות")} 🔧',68)),
  O(10.1,11.1,'M',big(f'{Y("עוצרים")}!',76)),
  O(11.1,11.84,'M',big(f'{Y("הפתעה")}! 😮',72)),
  O(11.84,12.8,'M',big(f'הבלם {Y("סגור")}',66)),
  O(12.8,13.7,'M',big(f'כברירת {Y("מחדל")}',58)),
  O(13.7,14.7,'M',big(f'{Y("החשמל")} ⚡',72)),
  O(14.7,15.62,'M',big(f'{Y("פותח")}',76)),
  O(15.62,16.6,'M',big(f'נגמר {Y("חשמל")}',62)),
  O(16.6,17.66,'M',big(f'הבלם {Y("נסגר")} 🔒',62)),
  O(17.66,19.94,'M',big(f'מה הכי {Y("מוזר")}<br>שקרה לכם במעלית?',42,40)),
  O(19.94,21.86,'M',big(f'{Y("שלחו")} 📩',68,40)),
  O(19.94,D,'B',SEND,1),
  O(21.86,D,'M',big(f'מחר: למה אין<br>קומה {Y("13")}?',48,40))]}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
