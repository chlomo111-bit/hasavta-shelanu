"""השכנים 03.12 : « למה המים החמים לא מגיעים מיד ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=17.7
cuts=[0,4.9,8.7,13.2,D]
TITLE=f'<div class=box style="font:900 32px/1.15 H">למה המים {Y("החמים")}<br>לא מגיעים מיד? 🚿</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 32px/1.15 H">למה המים {Y("החמים")}<br>לא מגיעים מיד? 🚿</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 18px/1.2 H">🏢 ביום ראשון: איך דוד שמש מחמם בלי חשמל?</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן שמחכה בכיור</div>'
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,4.9,8.45,10.7,14.0],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':[O(0,16.2,'T',TITLE,1),O(16.2,D,'T',END_T,1),
  O(0.0,1.0,'M',big(f'למה המים<br>{Y("החמים")}',60),1),
  O(1.0,1.95,'M',big(f'לא מגיעים<br>{Y("מיד")}? 🤔',60)),
  O(1.95,2.75,'M',big(f'כי {Y("הצינור")}',64)),
  O(2.75,3.45,'M',big(f'בין {Y("הדוד")}<br>לברז',56)),
  O(3.45,4.05,'M',big(f'מלא {Y("במים")}',64)),
  O(4.05,4.9,'M',big(f'{Y("שהתקררו")} 🥶',62)),
  O(4.9,5.8,'M',big(f'פותחים {Y("ברז")}',60)),
  O(5.8,6.7,'M',big(f'והמים {Y("הקרים")}',60)),
  O(6.7,7.5,'M',big(f'הולכים {Y("לביוב")} 🗑️',54)),
  O(7.5,8.7,'M',big(f'עד שהחמים<br>{Y("מגיעים")} 🔥',54)),
  O(8.7,9.85,'M',big(f'ובבניינים {Y("גדולים")}',54)),
  O(9.85,10.7,'M',big(f'יש {Y("פתרון")} 💡',64)),
  O(10.7,11.5,'M',big(f'{Y("משאבה")} 🔄',68)),
  O(11.5,12.7,'M',big(f'מים חמים<br>{Y("בלולאה")}',56)),
  O(12.7,13.8,'M',big(f'החמים {Y("כבר")}<br>מחכים',56)),
  O(13.8,14.7,'M',big(f'ליד {Y("הברז")} 🚰',64)),
  O(14.7,16.2,'M',big(f'כמה זמן {Y("מחכים")}<br>לחמים? ⏳',50),1),
  O(16.2,D,'M',big(f'{Y("שלחו")} 📩',72,40)),
  O(16.2,D,'B',SEND,1)]}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
