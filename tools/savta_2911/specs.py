"""Specs Hanouka ép.4 (29.11) « למה קוראים להם מכבים ? » — compose.py. Usage : python3 specs.py <dossier_clip>"""
import json, sys
from cut import m as MM, TOTAL
R = sys.argv[1]
Y = lambda s: f'<span class=y>{s}</span>'
O = lambda t0, t1, pos, h, np=0: {'t0': round(t0, 2), 't1': round(t1, 2), 'pos': pos, 'html': h, 'np': np}
big = lambda s, sz=84: f'<div style="font:900 {sz}px/1.1 H;text-shadow:0 4px 22px #000">{s}</div>'
D = round(TOTAL + .05, 2)
# (texte, début brut, fin brut, taille)
W = [(f'למה', .18, .42, 100), ('קוראים להם', .46, .96, 78), (f'{Y("מכבים")}?', .98, 1.56, 110),
     ('לפני יותר', 2.02, 2.6, 78), (f'{Y("אלפיים")} שנה', 2.66, 3.7, 84), (f'מלך {Y("זר")}', 4.04, 4.7, 90),
     (f'{Y("אסר")} על המסורת', 4.74, 5.86, 70), (Y('מתתיהו'), 6.14, 6.76, 96), (f'אמר {Y("לא!")}', 6.8, 7.7, 104),
     ('כשהוא נפטר', 8.1, 8.86, 78), (f'בנו {Y("יהודה")}', 9.2, 9.84, 88), ('לקח את הפיקוד', 9.92, 11.12, 70),
     ('ורק אותו', 11.22, 11.92, 80), (f'קראו {Y("המכבי")}', 12.0, 12.96, 90), ('ועכשיו', 13.4, 13.78, 90), (f'{Y("ההפתעה!")}', 13.82, 14.5, 90),
     ('אף אחד', 14.94, 15.4, 90), ('לא יודע', 15.42, 15.82, 84), (f'בוודאות {Y("למה?")}', 15.84, 16.9, 76),
     (f'אולי {Y("פטיש")} 🔨', 17.3, 18.3, 80), (f'אולי {Y("ראשי תיבות")}', 18.42, 19.5, 64),
     (f'{Y("מ")}י {Y("כ")}מוכה<br>{Y("ב")}אלים {Y("י")}״י', 19.9, 21.3, 58), (f'מה אתם<br>{Y("מנחשים?")}', 21.6, 22.8, 84),
     (f'{Y("שלחו")} לסבתא<br>שלכם 💌', 23.0, 24.6, 72), (f'עוד {Y("5")} ימים<br>לחנוכה 🕎', 24.76, 26.5, 76),
     ('מחר:', 26.66, 27.5, 90), (f'איך {Y("מעטים")}<br>ניצחו {Y("רבים")}?', 27.6, 29.55, 70)]
ov = [O(0, D, 'T', '<div class=pill style="background:#3fa7ff;color:#07203d;font:900 24px/1.2 H">🕎 חנוכה · עוד 5 ימים</div>', 1)]
for i, (s, a, b, sz) in enumerate(W):
    t0 = 0 if i == 0 else MM(a) - .03
    t1 = D if i == len(W) - 1 else MM(W[i + 1][1]) - .03
    ov.append(O(t0, t1, 'M', f'<div class=box>{big(s, sz)}</div>' if False else big(s, sz), 1 if i == 0 else 0))
tq = MM(21.6)
ov.append(O(tq, MM(23.0), 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 28px/1.25 H">🔨 פטיש או 🔤 ראשי תיבות?<br>כתבו לסבתא 👇</div>'))
ov.append(O(MM(23.0), D, 'B', '<div class=pill style="background:#FF8FB8;color:#2a0a18;font:900 28px/1.25 H">💌 שלחו לסבתא שלכם<br>או למי שקוראים לו מכבי</div>'))
hits = [0.0, MM(7.38), MM(12.88), MM(14.38), MM(17.62), MM(21.14), MM(25.72)]
reel = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 10}}, 'flash': .35, 'novg': 1.25, 'vgmax': .35, 'hits': [round(h, 2) for h in hits],
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': .04, 'speed': 1.0}], 'ov': ov}
json.dump(reel, open(f'{R}/../reel.json', 'w'), ensure_ascii=False)
print('ok', len(ov), D)
