"""השכנים 14.12 : « למה הדלת של הבניין נסגרת לאט ? » (ferme-porte : ressort + huile ; surprise : l'effort d'ouverture charge le ressort). Usage: python3 specs.py <dossier_clips>"""
import json, sys
R=sys.argv[1]
C={'a':{'dir':f'{R}/a','fps':30}}
Y=lambda s:f'<span class=y>{s}</span>'
O=lambda t0,t1,pos,h,np=0:{'t0':t0,'t1':t1,'pos':pos,'html':h,'np':np}
big=lambda s,sz=64,mt=0:f'<div class=box style="font:900 {sz}px/1.12 H;padding:6px 22px;margin-top:{mt}px">{s}</div>'
D=16.0
Wd=json.load(open('words_new.json'))
TT='למה הדלת של הבניין<br><span class=y>נסגרת לאט</span>? 🚪'
TITLE=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 20px/1.2 H">🏢 סודות הבניין</div>'
END_T=f'<div class=box style="font:900 30px/1.15 H">{TT}</div><br><div class=pill style="margin-top:8px;background:#FFC24B;color:#140c04;font:900 18px/1.2 H">🏢 מחר: הוויי-פיי של הערב</div>'
SEND='<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 22px/1.25 H">📩 שלחו לשכן שמחזיק לכם את הדלת 🚪</div>'
G=[(0,1,'למה','הדלת','🚪',64),(2,3,'של','הבניין','🏢',64),(4,5,'נסגרת','לאט?','🐢',68),(6,7,'בבניינים','רבים','🏘️',58),
(8,10,'מעל','הדלת','⬆️',62),(11,12,'יש','מנגנון','⚙️',60),(13,13,'','קפיץ','🌀',72),(14,15,'שסוגר','אותה','🚪',62),
(16,17,'ושמן','בתוך','🛢️',58),(18,19,'המנגנון','מאט','🐢',56),(20,21,'את','התנועה','⏳',60),(22,22,'','והפתעה','😮',70),
(23,24,'כשאתם','פותחים','🖐️',56),(25,26,'את','הדלת','🚪',62),(27,28,'אתם','טוענים','🔋',60),(29,30,'את','הקפיץ','🌀',62),
(31,32,'הכוח','שלכם','💪',64),(33,34,'הוא','שסוגר','🚪',62),(35,37,'אותה','אחר כך','⏳',58),(38,39,'אצל','מי','❓',68),
(40,42,'הדלת','כבדה מדי','😅',54),(43,44,'שלחו','לשכן','📩',68),(45,48,'שמחזיק','לכם דלת','🤝',54),(49,50,'מחר:','למה','❓',62),(51,53,'הוויי-פיי','מאט בערב','📶',50)]
ov=[O(0,Wd[38][1]-.05,'T',TITLE,1),O(Wd[38][1]-.05,D,'T',END_T,1)]
for gi,(i0,i1,pre,key,em,sz) in enumerate(G):
    t0=Wd[i0][1]; t1=(Wd[G[gi+1][0]][1] if gi+1<len(G) else D)
    if gi==0: t0=0
    h=(pre+'<br>' if pre else '')+Y(key)+' '+em
    ov.append(O(t0,t1,'M',big(h,sz),1 if gi in(0,len(G)-1) else 0))
ov.append(O(Wd[43][1]-.05,D,'B',SEND,1))
reel={'dur':D,'fps':30,'clips':C,'flash':.4,'novg':1.2,'vgmax':.35,
 'hits':[0.02,Wd[22][1],Wd[30][1],Wd[31][1]],
 'seg':[{'t0':0,'t1':D,'clip':'a','off':0,'zoom':.02}],
 'ov':ov}
json.dump(reel,open('reel.json','w'),ensure_ascii=False);print('ok',len(ov))
