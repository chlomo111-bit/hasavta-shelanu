"""Specs סבתא מזל 13.12 « למה בוכים מבצל ? » — compose.py. Usage : python3 specs.py <dossier_clip>"""
import json, sys
R = sys.argv[1]
Y = lambda s: f'<span class=y>{s}</span>'
O = lambda t0, t1, pos, h, np=0: {'t0': round(t0, 2), 't1': round(t1, 2), 'pos': pos, 'html': h, 'np': np}
big = lambda s, sz=84: f'<div style="font:900 {sz}px/1.1 H;text-shadow:0 4px 22px #000;margin-top:{-70 if "<br>" in s else 0}px">{s}</div>'
D = 16.4
W = [(f'למה<br>{Y("בוכים")}', 0.0, 88), (f'כשחותכים<br>{Y("בצל")}? 🧅', 0.57, 80), (f'{Y("בצל")} שלם', 1.67, 92), (f'לא {Y("מכיל")}', 2.41, 92),
     (f'את ה{Y("גז")}', 2.9, 100), (f'{Y("שמבכה")}', 3.15, 104), (f'אותנו! 😭', 3.64, 92), (f'רק<br>{Y("כשחותכים")}', 4.18, 84),
     (f'{Y("התאים")}<br>נפתחים', 5.2, 84), (f'{Y("אנזימים")}', 6.25, 92), (f'נפגשים! ✨', 6.58, 88), (f'ונוצר {Y("גז")} 💨', 7.32, 84),
     (f'שעולה<br>{Y("לעיניים")}', 8.06, 84), (f'והדמעות? 💧', 9.11, 92), (f'{Y("שוטפות")}', 10.15, 100), (f'אותו! ✨', 10.46, 100),
     (f'מי {Y("בוכה")}', 11.17, 92), (f'אצלכם<br>{Y("במטבח")}?', 11.48, 84), (f'{Y("שלחו")} 💌', 12.65, 104), (f'לסבתא<br>{Y("שלכם")}', 12.92, 92),
     (f'{Y("מחר")}:', 14.21, 100), (f'למה {Y("תפוח")}', 14.85, 88), (f'{Y("חתוך")}', 15.53, 100), (f'{Y("משחיר")}? 🍎', 15.78, 90)]
ov = [O(0, D, 'T', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 24px/1.2 H">🧅 למה? · סבתא מזל</div>', 1)]
for i, (s, a, sz) in enumerate(W):
    t1 = D if i == len(W) - 1 else W[i + 1][1]
    ov.append(O(a, t1, 'M', big(s, sz), 1 if i == 0 else 0))
ov.append(O(11.17, 12.65, 'B', '<div class=pill style="background:#8FD3FF;color:#07203d;font:900 26px/1.25 H">💬 מי בוכה אצלכם במטבח?<br>כתבו 👇</div>'))
ov.append(O(12.65, 14.21, 'B', '<div class=pill style="background:#FF8FB8;color:#2a0a18;font:900 28px/1.25 H">💌 שלחו לסבתא שלכם</div>'))
ov.append(O(14.21, D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 26px/1.25 H">🍎 מחר: למה תפוח חתוך משחיר?</div>'))
hits = [0.0, 1.67, 2.9, 4.5, 5.2, 7.0, 7.32, 9.11, 10.15, 11.17, 12.65, 14.21, 14.85]
reel = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 10}}, 'flash': .35, 'novg': 1.25, 'vgmax': .35, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': .04, 'speed': 1.0}], 'ov': ov}
json.dump(reel, open(f'{R}/../reel.json', 'w'), ensure_ascii=False)
print('ok', len(ov), D)
