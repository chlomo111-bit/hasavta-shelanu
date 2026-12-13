"""השכנים 13.12 : « למה המזגן מטפטף מים ? » Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
names=['a','b','c','d']
C={k:{'dir':f'{R}/{k}','fps':30} for k in names}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=20.0
cuts=[0,5.3,10.55,15.8,D]
Wd=json.load(open('words_new.json'))
TT='למה המזגן <span class=y>מטפטף</span><br>מים? 💧'
TITLE=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 18px/1.2 H">🏢 מחר: הדלת שנסגרת לאט</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן שמטפטף עליכם 💧</div>'
G=[(0,1,'למה','המזגן','❄️',60),(2,3,'מטפטף','מים?','💧',66),(4,5,'המזגן','לא','🚫',72),(6,7,'מייצר','מים','💦',66),
(8,10,'בתוכו יש','חלק','📦',60),(11,12,'','קר מאוד','🥶',68),(13,15,'וכמו כוס','תה','🧋',64),(16,18,'קר ביום','חם','☀️',64),
(19,20,'הלחות','שבאוויר','💨',54),(21,23,'מתעבה','לטיפות','💧',58),(24,26,'הטיפות יוצאות','החוצה','➡️',52),(27,28,'דרך','צינור','🔧',64),
(29,29,'','והפתעה','😮',70),(30,33,'המים האלה היו','באוויר','💨',50),(34,36,'של החדר','שלכם!','🏠',62),(37,39,'המזגן פשוט','סוחט','🤏',58),
(40,41,'אותם','החוצה','💦',62),(42,44,'אז טפטוף','בחוץ?','🌳',62),(45,46,'זה','רגיל','✅',72),(47,50,'אצל מי המזגן','מטפטף?','💧',50),
(51,52,'שלחו','לשכן','📩',68),(53,54,'שמטפטף','עליכם','😅',60),(55,56,'מחר:','למה','❓',62),(57,59,'הדלת','של הבניין','🚪',54),(60,61,'נסגרת','לאט?','🐢',66)]
ov=[O(0,Wd[51][1]-.05,'T',TITLE,1),O(Wd[51][1]-.05,D,'T',END_T,1)]
for gi,(i0,i1,pre,key,em,sz) in enumerate(G):
    t0=Wd[i0][1]; t1=(Wd[G[gi+1][0]][1] if gi+1<len(G) else D)
    if gi==0: t0=0
    h=(pre+'<br>' if pre else '')+Y(key)+' '+em
    ov.append(O(t0,t1,'M',big(h,sz),1 if gi in(0,len(G)-1) else 0))
ov.append(O(Wd[51][1]-.05,Wd[54][2]+.9,'B',SEND,1))
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,2.55,5.6,9.2,12.05,14.3,15.95],
 'seg':[{'t0':cuts[i],'t1':cuts[i+1],'clip':names[i],'off':0,'zoom':.02} for i in range(4)],
 'ov':ov}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok',len(ov))
