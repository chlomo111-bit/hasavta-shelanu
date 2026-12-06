"""השכנים 06.12 : « איך דוד שמש מחמם מים בלי משאבה ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=17.0
cuts=[0,4.3,8.6,12.9,D]
TITLE=f'<div class=box style="font:900 32px/1.15 H">איך {Y("דוד שמש")} מחמם מים<br>בלי משאבה? ☀️</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 32px/1.15 H">איך {Y("דוד שמש")} מחמם מים<br>בלי משאבה? ☀️</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 18px/1.2 H">🏢 מחר: למה הצינורות דופקים?</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן מהקומה העליונה</div>'
W=[(0,.62,'איך {Y}','דוד שמש',60),(.62,1.18,'מחמם {Y}','מים',64),(1.18,1.78,'בלי {Y}? 🤔','משאבה',62),
 (1.78,2.55,'{Y} ☀️','השמש',68),(2.55,3.3,'{Y} 🔥','מחממת',64),(3.3,3.85,'על {Y}','הגג',64),
 (3.85,4.4,'מים {Y}','חמים',64),(4.4,4.98,'{Y} יותר','קלים',62),(4.98,5.7,'ולכן {Y} ⬆️','עולים',58),
 (5.7,6.6,'אל {Y}','הדוד',64),(6.6,7.25,'{Y} 🥶','הקרים',64),(7.25,7.8,'{Y} ⬇️','יורדים',62),
 (7.8,8.35,'{Y} 🔄','מסתובבים',56),(8.35,9.1,'{Y}!','לבד',72),(9.1,9.8,'{Y} 🏢','ובישראל',56),
 (9.8,10.45,'{Y}','החוק',72),(10.45,11.2,'מחייב<br>{Y}','דוד שמש',54),(11.2,11.85,'בבניינים<br>{Y}','חדשים',54),
 (11.85,12.72,'מה יש<br>{Y}? 🤔','על הגג',56),(12.72,13.3,'{Y} 📩','שלחו',68),(13.3,14.2,'לשכן מהקומה<br>{Y}','העליונה',50)]
ov=[O(0,14.27,'T',TITLE,1),O(14.27,D,'T',END_T,1)]
for t0,t1,f,w,sz in W: ov.append(O(t0,t1,'M',big(f.replace('{Y}',Y(w)),sz),1 if t0==0 else 0))
ov+= [O(14.27,15.0,'M',big(f'{Y("מחר")}:',72)),O(15.0,15.55,'M',big(f'למה {Y("הצינורות")}',54)),
      O(15.55,16.3,'M',big(f'{Y("דופקים")} 🔨',64)),O(16.3,D,'M',big(f'כשסוגרים {Y("ברז")}?',50),1),
      O(12.72,14.27,'B',SEND,1)]
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,3.85,6.65,9.15,12.76],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':ov}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
