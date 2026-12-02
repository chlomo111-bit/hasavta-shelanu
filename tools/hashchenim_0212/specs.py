"""השכנים 02.12 : « למה האור בחדר המדרגות נכבה לבד ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=16.5
cuts=[0,5.1,9.8,14.2,D]
TITLE=f'<div class=box style="font:900 32px/1.15 H">למה האור בחדר<br>המדרגות {Y("נכבה")}? 💡</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 32px/1.15 H">למה האור בחדר<br>המדרגות {Y("נכבה")}? 💡</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 19px/1.2 H">🏢 מחר: למה המים החמים לא מגיעים מיד?</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן ששוכח לכבות אור</div>'
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,2.85,5.15,6.9,9.15],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':[O(0,14.3,'T',TITLE,1),O(14.3,D,'T',END_T,1),
  O(0.0,1.2,'M',big(f'למה {Y("האור")}<br>בחדר המדרגות',52),1),
  O(1.2,1.95,'M',big(f'{Y("נכבה")} לבד? 🤔',62)),
  O(1.95,2.8,'M',big(f'לוחצים<br>פעם {Y("אחת")}',60)),
  O(2.8,3.55,'M',big(f'והאור {Y("נדלק")} 💡',60)),
  O(3.55,4.3,'M',big(f'אחרי זמן {Y("קצוב")}',54)),
  O(4.3,5.2,'M',big(f'נכבה {Y("בעצמו")}',62)),
  O(5.2,5.75,'M',big(f'והסיבה? 🤔',64)),
  O(5.75,6.9,'M',big(f'{Y("החשבון")}! 🧾',72)),
  O(6.9,7.9,'M',big(f'בבניינים<br>{Y("משותפים")} רבים',56)),
  O(7.9,9.15,'M',big(f'החשמל של<br>חדר {Y("המדרגות")}',56)),
  O(9.15,9.8,'M',big(f'{Y("משותף")} לכולם',58)),
  O(9.8,10.6,'M',big(f'ואף אחד<br>לא {Y("ממהר")}',60)),
  O(10.6,11.25,'M',big(f'לכבות 💡',68)),
  O(11.25,12.45,'M',big(f'אתם {Y("מכבים")}<br>אחרי עצמכם?',54),1),
  O(12.45,14.25,'M',big(f'{Y("שלחו")} 📩',72,40)),
  O(12.45,D,'B',SEND,1),
  O(14.3,D,'M',big(f'מחר: למה המים<br>{Y("החמים")} לא מגיעים<br>מיד? 🚿',40,40))]}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
