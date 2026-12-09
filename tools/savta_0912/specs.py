"""Specs סבתא מזל 09.12 « למה אוכלים דג בליל שבת ? » — compose.py. Usage : python3 specs.py <dossier_clip>"""
import json, sys
R = sys.argv[1]
Y = lambda s: f'<span class=y>{s}</span>'
O = lambda t0, t1, pos, h, np=0: {'t0': round(t0, 2), 't1': round(t1, 2), 'pos': pos, 'html': h, 'np': np}
big = lambda s, sz=84: f'<div style="font:900 {sz}px/1.1 H;text-shadow:0 4px 22px #000;margin-top:{-70 if "<br>" in s else 0}px">{s}</div>'
D = 17.65
# (texte, début, taille) — temps de la voix coupée
W = [(f'למה<br>{Y("אוכלים")}', 0.0, 84), (f'{Y("דג")} 🐟<br>בליל שבת?', 0.57, 76), (f'לפי {Y("המסורת")}', 1.67, 80),
     (f'{Y("שבת")} 🕯️', 2.65, 104), (f'{Y("עונג")} 😋', 3.70, 104), (f'הדג — {Y("מאכל")}', 4.32, 80), (f'{Y("מכובד")} 👑', 5.39, 96),
     (f'בזמן {Y("התלמוד")} 📜', 6.41, 72), (f'ויש עוד<br>{Y("הסברים")}!', 7.15, 80), (f'{Y("למשל")}:', 8.28, 100),
     (f'דג = {Y("4")} + {Y("3")}', 9.36, 84), (f'{Y("שבע")}! 7️⃣', 10.10, 110), (f'כמו היום<br>ה{Y("שביעי")} ✨', 11.55, 80),
     (f'מה על {Y("השולחן")}<br>בשישי?', 12.47, 76), (f'{Y("שלחו")} 💌', 14.13, 100), (f'{Y("מחר")}:', 15.63, 100), (f'למה {Y("בצק")}<br>מתפיח? 🍞', 16.62, 76)]
ov = [O(0, D, 'T', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 24px/1.2 H">🕯️ למה? · סבתא מזל</div>', 1)]
for i, (s, a, sz) in enumerate(W):
    t1 = D if i == len(W) - 1 else W[i + 1][1]
    ov.append(O(a, t1, 'M', big(s, sz), 1 if i == 0 else 0))
ov.append(O(12.47, 14.13, 'B', '<div class=pill style="background:#8FD3FF;color:#07203d;font:900 26px/1.25 H">💬 מה אצלכם על השולחן בשישי?<br>כתבו 👇</div>'))
ov.append(O(14.13, 15.63, 'B', '<div class=pill style="background:#FF8FB8;color:#2a0a18;font:900 28px/1.25 H">💌 שלחו לסבתא שלכם</div>'))
ov.append(O(15.63, D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 26px/1.25 H">🍞 מחר: למה בצק מתפיח?</div>'))
hits = [0.0, 2.65, 4.32, 9.36, 11.55, 14.13, 16.98]
reel = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 10}}, 'flash': .35, 'novg': 1.25, 'vgmax': .35, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': .04, 'speed': 1.0}], 'ov': ov}
json.dump(reel, open(f'{R}/../reel.json', 'w'), ensure_ascii=False)
print('ok', len(ov), D)
