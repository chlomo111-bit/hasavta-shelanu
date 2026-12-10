"""Specs סבתא מזל 09.12 « למה אוכלים דג בליל שבת ? » — compose.py. Usage : python3 specs.py <dossier_clip>"""
import json, sys
R = sys.argv[1]
Y = lambda s: f'<span class=y>{s}</span>'
O = lambda t0, t1, pos, h, np=0: {'t0': round(t0, 2), 't1': round(t1, 2), 'pos': pos, 'html': h, 'np': np}
big = lambda s, sz=84: f'<div style="font:900 {sz}px/1.1 H;text-shadow:0 4px 22px #000;margin-top:{-70 if "<br>" in s else 0}px">{s}</div>'
D = 17.05
# (texte, début, taille) — temps de la voix coupée
W = [(f'למה<br>{Y("בצק")}', 0.0, 84), (f'{Y("מתפיח")}? 🍞', 0.57, 84), (f'יש בו<br>{Y("שמרים")}', 1.33, 80), (f'{Y("פטרייה")} 🍄', 2.15, 84),
     (f'{Y("וחיה")}!', 2.95, 104), (f'היא {Y("אוכלת")}', 3.65, 80), (f'{Y("סוכר")} 🍬', 4.14, 104), (f'{Y("נושפת")}', 5.07, 96),
     (f'{Y("גז")} 💨', 5.61, 110), (f'{Y("גלוטן")}', 6.07, 100), (f'תופס את ה{Y("גז")}', 6.94, 70), (f'{Y("אלפי")}<br>{Y("בועות")}', 7.31, 84),
     (f'והבצק<br>{Y("גדל")}! 🚀', 8.32, 92), (f'{Y("כלומר")}:', 9.36, 96), (f'{Y("החורים")}<br>בלחם', 10.09, 84), (f'{Y("נשיפות")}<br>של פטרייה', 11.04, 76),
     (f'מה הכי<br>{Y("מריח")}?', 12.14, 80), (f'{Y("סבתא")}?', 13.06, 100), (f'{Y("שלחו")} 💌', 13.55, 100), (f'{Y("ביום ראשון")}:', 14.77, 70),
     (f'למה {Y("בוכים")}<br>מבצל? 🧅', 15.82, 76)]
ov = [O(0, D, 'T', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 24px/1.2 H">🍞 למה? · סבתא מזל</div>', 1)]
for i, (s, a, sz) in enumerate(W):
    t1 = D if i == len(W) - 1 else W[i + 1][1]
    ov.append(O(a, t1, 'M', big(s, sz), 1 if i == 0 else 0))
ov.append(O(12.14, 13.55, 'B', '<div class=pill style="background:#8FD3FF;color:#07203d;font:900 26px/1.25 H">💬 מה הכי מריח אצל סבתא?<br>כתבו 👇</div>'))
ov.append(O(13.55, 14.77, 'B', '<div class=pill style="background:#FF8FB8;color:#2a0a18;font:900 28px/1.25 H">💌 שלחו לסבתא שלכם</div>'))
ov.append(O(14.77, D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 26px/1.25 H">🧅 ביום ראשון: למה בוכים מבצל?</div>'))
hits = [0.0, 1.54, 3.84, 5.07, 8.32, 10.09, 12.14, 13.55, 14.77]
reel = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 10}}, 'flash': .35, 'novg': 1.25, 'vgmax': .35, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': .04, 'speed': 1.0}], 'ov': ov}
json.dump(reel, open(f'{R}/../reel.json', 'w'), ensure_ascii=False)
print('ok', len(ov), D)
