"""השכנים 10.12 : « למה שומעים את הצעדים של השכן מלמעלה ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=21.09
cuts=[0,5.3,10.55,15.8,D]
TT='למה שומעים את {Y}הצעדים{/Y}<br>של השכן מלמעלה? 👣'.replace('{Y}','<span class=y>').replace('{/Y}','</span>')
TITLE=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 18px/1.2 H">🏢 ביום ראשון: המזגן המטפטף</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן שמלמעלה. בעדינות 😉</div>'
W=[(0,.56,'למה {Y}','שומעים',54),(.56,1.04,'{Y} 👣','הצעדים',60),(1.04,1.85,'של השכן<br>{Y} ⬆️','מלמעלה',50),
 (1.85,2.7,'{Y} 👣','צעד אחד',58),(2.7,3.37,'ובתקרה<br>{Y}','שלכם',54),(3.37,3.93,'זה<br>{Y} ⚡','רעם',72),
 (3.93,4.69,'{Y} 👇','הסיבה',64),(4.69,5.17,'{Y}','צעדים',64),(5.17,5.84,'רעש<br>{Y} 💥','מכה',64),
 (5.84,6.73,'הם לא עוברים<br>{Y} ❌','באוויר',48),(6.73,7.24,'הם {Y}','נכנסים',58),(7.24,8.08,'ישר ל{Y} ⬇️','רצפה',62),
 (8.08,8.9,'רצים דרך<br>{Y}','הקירות',54),(8.9,9.32,'של {Y}','הבניין',60),(9.32,10.42,'והתקרה<br>{Y} 〰️','רוטטת',58),
 (10.42,10.95,'כמו {Y} 🥁','תוף',72),(10.95,11.77,'{Y}! 😮','והפתעה',64),(11.77,12.42,'גם קיר<br>{Y} 🧱','עבה',68),
 (12.42,13.09,'שחוסם<br>{Y} 🔇','קולות',56),(13.09,13.9,'{Y} 🚫','לא עוצר',58),(13.9,14.97,'כי זה לא קול<br>{Y}','באוויר',48),
 (14.97,15.75,'זה {Y}! 〰️','רעידה',66),(15.75,16.96,'אצל מי התקרה<br>{Y}? 🥁','רועדת',50),
 (16.96,17.55,'{Y} 📩','שלחו',68),(17.55,18.16,'לשכן<br>{Y}','שמלמעלה',52),(18.16,19.06,'{Y} 😉','בעדינות',62),
 (19.06,19.96,'ביום {Y}','ראשון',64),(19.96,20.55,'למה<br>{Y}','המזגן',60),(20.55,D,'{Y}? 💧','מטפטף',66)]
ov=[O(0,16.96,'T',TITLE,1),O(16.96,D,'T',END_T,1)]
for i,(t0,t1,f,w,sz) in enumerate(W): ov.append(O(t0,t1,'M',big(f.replace('{Y}',Y(w)),sz),1 if t0==0 or i==len(W)-1 else 0))
ov.append(O(16.96,19.06,'B',SEND,1))
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,2.1,6.9,11.0,13.1,15.1,17.0],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':ov}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok')
