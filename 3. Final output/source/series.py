# Generates carousels 02-06 (5 slides each, 1080x1350) for Enermax Systems.
# Run: python3 series.py  -> writes cNN-sN.html next to this file + render list.
import json, pathlib
D = pathlib.Path(__file__).parent

DEV = 'unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF'
LAT = 'unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF,U+2212'
CSS = ''.join(
    f"@font-face{{font-family:Poppins;font-weight:{w};src:url(fonts/poppins-devanagari-{f}-normal.woff2);{DEV}}}"
    f"@font-face{{font-family:Poppins;font-weight:{w};src:url(fonts/poppins-latin-{f}-normal.woff2);{LAT}}}"
    for w, f in [(800, 700), (700, 600), (600, 600)]) + """
:root{--red:#E03A2F;--ink:#14171C;--paper:#F4F1EC;--amber:#FFB400}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:Poppins,sans-serif;position:relative;overflow:hidden}
.dark{background:radial-gradient(ellipse at 85% 10%,#2a2320 0%,var(--ink) 55%);color:#fff}
.light{background:var(--paper);color:var(--ink)}
.red{background:linear-gradient(160deg,#E8453A,#B82A21);color:#fff}
.logo{position:absolute;left:64px;top:56px;height:96px;background:#F4F1EC;border-radius:20px;padding:6px 14px;display:flex;align-items:center}
.logo img{height:80px;mix-blend-mode:multiply}
.logo.clear{background:none;padding:0}.logo.clear img{mix-blend-mode:normal}
.pg{position:absolute;right:64px;top:80px;font:600 28px Poppins;opacity:.6;letter-spacing:2px}
.foot{position:absolute;left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;align-items:center;font:600 26px Poppins;opacity:.85}
.swipe{display:flex;align-items:center;gap:14px;font:700 30px Poppins}.swipe svg{width:64px}
h1{font-weight:800;line-height:1.28}
.a{color:var(--amber)}.r{color:var(--red)}
.rule{width:96px;height:8px;background:var(--red);border-radius:4px}
.chip{display:inline-block;background:var(--red);color:#fff;padding:8px 28px;border-radius:40px;font:700 30px Poppins}
.lbl{font:700 28px Poppins;letter-spacing:1px;color:var(--red);text-transform:uppercase}
.dark .lbl{color:var(--amber)}
.wrap{position:absolute;left:64px;right:64px}
.card{border-radius:32px;padding:36px 40px}
.light .card{background:#fff;box-shadow:0 14px 40px rgba(20,23,28,.08)}
.dark .card{background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.10)}
.q{font:800 48px/1.3 Poppins}
.ans{font:600 33px/1.55 Poppins;opacity:.82;margin-top:14px}
.note{font:600 24px/1.5 Poppins;opacity:.6}
"""

ARROW = '<svg viewBox="0 0 64 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h58M48 3l12 9-12 9"/></svg>'
RENDER = []

def page(c, n, cls, body, foot=True):
    logo = '<div class="logo clear"><img src="logo-clear.png"></div>' if cls == 'light' else '<div class="logo"><img src="logo.jpg"></div>'
    f = (f'<div class="foot"><span>enermaxsolar.site</span><span class="swipe">पुढे स्वाइप करा {ARROW}</span></div>') if foot else ''
    html = (f'<!DOCTYPE html><html lang="mr"><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{cls}">{logo}<div class="pg">0{n}/05</div>{body}{f}</body></html>')
    name = f'c{c:02d}-s{n}.html'
    (D / name).write_text(html, encoding='utf-8')
    RENDER.append([name, c, n])

RAYS = ''.join(f'<rect x="-6" y="-190" width="12" height="46" rx="6" fill="FILL" transform="rotate({a})"/>' for a in range(0, 360, 20))

def cta(c, head, accent, text, button='आजच संपर्क करा →'):
    page(c, 5, 'red', foot=False, body=f'''
<svg viewBox="-200 -200 400 400" style="position:absolute;right:-160px;top:-120px;width:620px;opacity:.22">{RAYS.replace('FILL','#fff')}<circle r="105" fill="#fff"/></svg>
<div class="wrap" style="top:270px">
 <h1 style="font-size:108px">{head}</h1>
 <div style="font:800 50px/1.3 Poppins;margin-top:22px;color:#FFE08A">{accent}</div>
 <div style="font:600 32px/1.5 Poppins;margin-top:18px;max-width:920px">{text}</div>
 <div style="display:inline-block;margin-top:44px;background:#fff;color:var(--red);font:800 46px Poppins;padding:18px 56px;border-radius:80px">{button}</div>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;background:rgba(20,23,28,.88);border-radius:32px;padding:34px 40px;font:600 31px/1.6 Poppins">
  <div>📞 <b style="font-weight:600;font-size:34px">+91 9607911281</b></div>
  <div>🌐 <b style="font-weight:600;font-size:34px">enermaxsolar.site</b></div>
  <div>📍 प्लॉट नं. M-76, MIDC अंबड, नाशिक – 422010</div>
  <div style="color:var(--amber);margin-top:6px">✔ ISO 9001:2015 प्रमाणित • 2004 पासून</div></div>''')

def sun(x, y, w, op=1):
    return (f'<svg viewBox="-200 -200 400 400" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;opacity:{op}">'
            '<defs><radialGradient id="sg"><stop offset="0" stop-color="#FFD34D"/><stop offset="1" stop-color="#F08A1C"/></radialGradient></defs>'
            f'{RAYS.replace("FILL","#FFB400")}<circle r="105" fill="url(#sg)"/></svg>')

def check(ok, light=False):
    if ok is True:  return '<span style="color:#2FA84F;font-weight:800">✔</span>'
    if ok is False: return '<span style="color:var(--red);font-weight:800">✘</span>'
    return ok

# =====================================================================
# Carousel 02: 5 questions to ask before installing solar (FAQ)
# =====================================================================
page(2, 1, 'dark', f'''
<div style="position:absolute;right:-70px;top:640px;width:560px;height:560px;border-radius:50%;background:radial-gradient(circle,#FFD34D 0%,#F59A1A 62%,rgba(245,154,26,0) 63%);"></div>
<div style="position:absolute;right:-70px;top:640px;width:560px;height:560px;display:flex;align-items:center;justify-content:center;font:800 400px/1 Poppins;color:var(--ink)">?</div>
<div style="position:absolute;right:400px;top:760px;width:110px;height:110px;border-radius:50%;border:6px solid var(--amber);display:flex;align-items:center;justify-content:center;font:800 64px Poppins;color:var(--amber)">?</div>
<div class="wrap" style="top:225px">
 <span class="chip">सोलर घेण्याआधी</span>
 <h1 style="font-size:104px;margin-top:30px">सोलर बसवण्याआधी<br>हे <span class="a">5 प्रश्न</span><br>नक्की विचारा.</h1>
</div>
<div class="wrap" style="top:990px;right:520px;font:700 38px/1.45 Poppins">एक चुकीचा निर्णय<br><span class="a">25 वर्षं</span> महागात पडू शकतो.</div>
''')

def qa(num, q, a):
    return f'<div class="card" style="margin-bottom:40px;padding:44px 44px"><div class="lbl">प्रश्न {num}</div><div class="q" style="margin-top:6px">{q}</div><div class="ans">{a}</div></div>'

page(2, 2, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:80px;margin:20px 0 36px">पैसे आणि<br><span class="r">अनुदान</span></h1>
 {qa(1,'सोलरसाठी खर्च किती येतो?','खर्च सिस्टमची क्षमता (kW), पॅनेल-इन्व्हर्टरचा दर्जा आणि छताच्या रचनेवर ठरतो. म्हणून साइट पाहणी करूनच अचूक कोटेशन घ्या.')}
 {qa(2,'सरकारी अनुदान मिळतं का?','हो. PM सूर्य घर योजनेत पात्र घरगुती ग्राहकांना ₹78,000 पर्यंत अनुदान मिळू शकतं (3 kW आणि अधिक क्षमतेसाठी).')}
</div>''')

page(2, 3, 'dark', f'''
<div class="wrap" style="top:225px">
 <h1 style="font-size:80px;margin:0 0 36px">जागा आणि<br><span class="a">आयुष्य</span></h1>
 {qa(3,'छतावर किती जागा लागते?','साधारण 1 kW साठी 80–100 चौ. फूट सावली नसलेली जागा लागते. दक्षिण दिशेचं मोकळं छत सर्वोत्तम.')}
 {qa(4,'सोलर किती वर्षं टिकतो?','दर्जेदार पॅनेल 25 वर्षांपर्यंत वीज देतात. इन्व्हर्टरची वॉरंटी साधारण 5–10 वर्षांची असते.')}
</div>''')

page(2, 4, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <div class="lbl" style="margin-top:28px">प्रश्न 5</div>
 <h1 style="font-size:78px;margin:8px 0 30px">गुंतवणूक किती<br>वर्षांत <span class="r">वसूल</span> होते?</h1>
 <div class="card" style="text-align:center;padding:44px 40px">
  <div style="font:800 150px/1.1 Poppins;color:var(--red)">4–6</div>
  <div style="font:800 52px/1.3 Poppins">वर्षांत (साधारण)</div>
  <div class="ans" style="margin-top:18px">त्यानंतर पॅनेलच्या उरलेल्या आयुष्यात<br>जवळपास <b>मोफत वीज</b>.</div>
 </div>
 <div class="note" style="margin-top:26px">* वीज वापर, वीज दर आणि अनुदानानुसार कालावधी बदलतो.</div>
</div>''')

cta(2, 'प्रश्न तुमचे,<br>उत्तर आमचं.', 'तुमच्या छतानुसार अचूक माहिती.',
    '2004 पासून घर, सोसायटी आणि उद्योगांसाठी रूफटॉप सोलर. तुमचे सगळे प्रश्न आम्हाला विचारा.')

# =====================================================================
# Carousel 03: Will solar work during a power cut?
# =====================================================================
BULB = '''<svg viewBox="0 0 300 420" style="position:absolute;right:40px;top:760px;width:330px">
<defs><radialGradient id="gl" cx=".45" cy=".4"><stop offset="0" stop-color="#3a3f4a"/><stop offset="1" stop-color="#1c2027"/></radialGradient></defs>
<path d="M150 20c-70 0-125 52-125 122 0 45 22 78 50 104 16 15 25 33 25 52v22h100v-22c0-19 9-37 25-52 28-26 50-59 50-104C275 72 220 20 150 20z" fill="url(#gl)" stroke="#FFB400" stroke-width="8"/>
<path d="M120 300v-70l30-40 30 40v70" fill="none" stroke="#6b7280" stroke-width="7" stroke-linejoin="round"/>
<rect x="98" y="322" width="104" height="22" rx="8" fill="#9aa1ad"/><rect x="104" y="350" width="92" height="20" rx="8" fill="#7b828e"/><rect x="114" y="376" width="72" height="20" rx="8" fill="#5f6672"/>
<circle cx="238" cy="70" r="46" fill="#E03A2F"/><path d="M216 48l44 44M260 48l-44 44" stroke="#fff" stroke-width="10" stroke-linecap="round"/>
</svg>'''
page(3, 1, 'dark', f'''
{BULB}
<div class="wrap" style="top:225px">
 <span class="chip">सर्वात जास्त विचारला जाणारा प्रश्न</span>
 <h1 style="font-size:128px;margin-top:30px">लाईट गेली,<br>तर <span class="a">सोलर</span><br>चालेल का?</h1>
</div>
<div class="wrap" style="top:1010px;right:420px;font:700 38px/1.45 Poppins">उत्तर <span class="a">'हो'</span> पण आहे<br>आणि <span class="a">'नाही'</span> पण.</div>
''')

def sysrow(name, tag, desc):
    return f'''<div class="card" style="margin-bottom:26px;display:flex;gap:30px;align-items:center">
<div style="flex:none;width:150px;height:150px;border-radius:30px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;font:800 34px/1.2 Poppins">{tag}</div>
<div><div class="q">{name}</div><div class="ans" style="margin-top:6px">{desc}</div></div></div>'''
page(3, 2, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:74px;margin:20px 0 36px">उत्तर तुमच्या<br><span class="r">सिस्टमवर</span> अवलंबून.</h1>
 {sysrow('ऑन-ग्रिड','ग्रिड','ग्रिडशी जोडलेली, बॅटरी नाही. वीज बिल कमी करण्यासाठी सर्वात लोकप्रिय.')}
 {sysrow('हायब्रिड','ग्रिड +<br>बॅटरी','बिलात बचत आणि लाईट गेल्यावर बॅटरीतून बॅकअप.')}
 {sysrow('ऑफ-ग्रिड','बॅटरी','ग्रिडशी जोडणी नाही. जिथे वीज पुरवठा नाही, तिथे उपयोगी.')}
</div>''')

page(3, 3, 'dark', f'''
<div class="wrap" style="top:225px">
 <h1 style="font-size:84px">ऑन-ग्रिड सोलर<br>लाईट गेल्यावर<br><span class="a">बंद का होतो?</span></h1>
 <div style="font:600 40px/1.6 Poppins;margin-top:44px;opacity:.9">वीज गेल्यावर इन्व्हर्टर आपोआप बंद होतो, जेणेकरून ग्रिडवर दुरुस्ती करणाऱ्या कर्मचाऱ्यांना <span class="a">विजेचा धक्का</span> बसू नये.</div>
 <div class="card" style="margin-top:60px;padding:48px 44px;border-color:var(--amber)">
  <div class="lbl">लक्षात ठेवा</div>
  <div class="q" style="margin-top:8px">याला 'Anti-Islanding' म्हणतात.</div>
  <div class="ans">हा दोष नाही, तर सुरक्षेसाठीचा नियम आहे.</div>
 </div>
</div>''')

rows = [('वीज बिलात बचत', True, True, True), ('लाईट गेल्यावर बॅकअप', False, True, True),
        ('बॅटरी लागते', False, True, True), ('नेट मीटरिंग', True, True, False), ('सुरुवातीचा खर्च', 'कमी', 'जास्त', 'जास्त')]
tr = ''.join(f'<tr><td style="text-align:left;font:700 30px Poppins">{r[0]}</td>' + ''.join(f'<td>{check(v)}</td>' for v in r[1:]) + '</tr>' for r in rows)
page(3, 4, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:76px;margin:20px 0 36px">तुमच्यासाठी<br><span class="r">कोणती सिस्टम?</span></h1>
 <div class="card" style="padding:20px 30px">
 <table style="width:100%;border-collapse:collapse;text-align:center;font:800 34px Poppins">
  <tr style="color:var(--red);font:800 30px Poppins"><td></td><td style="padding:18px 0">ऑन-ग्रिड</td><td>हायब्रिड</td><td>ऑफ-ग्रिड</td></tr>
  {tr.replace('<td', '<td style="padding:22px 6px;border-top:2px solid #eee"')}
 </table></div>
 <div class="note" style="margin-top:24px">लाईट क्वचित जाते? ऑन-ग्रिड पुरेसं. वारंवार पॉवर कट? हायब्रिड निवडा.</div>
</div>''')

cta(3, 'गरज ओळखा,<br>योग्य सोलर निवडा.', 'चुकीची सिस्टम = वाया गेलेली गुंतवणूक.',
    'तुमच्या वापरानुसार आणि पॉवर कटच्या प्रमाणानुसार योग्य सिस्टम निवडण्यासाठी आमच्या तज्ञांशी बोला.')

# =====================================================================
# Carousel 04: How many kW does your home need?
# =====================================================================
def bill(units, big=False, rot=-6, extra=''):
    s = 1.25 if big else 1
    return f'''<div style="{extra};width:{int(420*s)}px;transform:rotate({rot}deg);background:#fff;color:var(--ink);border-radius:24px;padding:{int(34*s)}px;box-shadow:0 30px 60px rgba(0,0,0,.35)">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:800 {int(36*s)}px Poppins">वीज बिल</div><div style="width:{int(54*s)}px;height:{int(54*s)}px;border-radius:50%;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 {int(30*s)}px Poppins">⚡</div></div>
<div style="height:10px;background:#eee;border-radius:5px;margin:{int(24*s)}px 0 14px;width:80%"></div><div style="height:10px;background:#eee;border-radius:5px;width:60%"></div>
<div style="margin:{int(26*s)}px -{int(14*s)}px;background:#FFF1CC;border:4px solid var(--amber);border-radius:16px;padding:{int(14*s)}px {int(18*s)}px;display:flex;justify-content:space-between;font:800 {int(30*s)}px Poppins"><span>एकूण युनिट्स</span><span class="r">{units}</span></div>
<div style="height:10px;background:#eee;border-radius:5px;margin-bottom:14px;width:70%"></div><div style="height:10px;background:#eee;border-radius:5px;width:45%"></div></div>'''

page(4, 1, 'dark', f'''
{bill(360, extra='position:absolute;right:110px;top:770px')}
<div style="position:absolute;right:50px;top:1050px;width:180px;height:180px;border-radius:50%;background:var(--amber);color:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;font:800 62px/1 Poppins;box-shadow:0 20px 40px rgba(0,0,0,.4)">3<span style="font-size:40px">kW</span></div>
<div class="wrap" style="top:225px">
 <span class="chip">1 मिनिटात हिशोब</span>
 <h1 style="font-size:112px;margin-top:30px">तुमच्या घराला<br><span class="a">किती kW</span><br>सोलर लागेल?</h1>
</div>
<div class="wrap" style="top:1000px;right:600px;font:700 38px/1.45 Poppins">उत्तर तुमच्या<br><span class="a">वीज बिलातच</span> आहे.</div>
''')

page(4, 2, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <div class="lbl" style="margin-top:28px">स्टेप 1</div>
 <h1 style="font-size:84px;margin:8px 0 10px">बिलावरचे<br><span class="r">'युनिट्स'</span> शोधा.</h1>
</div>
{bill(360, big=True, rot=-3, extra='position:absolute;left:250px;top:640px')}
<div class="wrap" style="top:1080px;font:600 32px/1.5 Poppins;opacity:.82">मागच्या 12 महिन्यांचा <b>सरासरी मासिक वापर</b> काढा — उन्हाळा आणि हिवाळा दोन्ही धरून.</div>
''')

page(4, 3, 'dark', f'''
<div class="wrap" style="top:225px">
 <div class="lbl">स्टेप 2</div>
 <h1 style="font-size:84px;margin:8px 0 40px">हा सोपा<br><span class="a">फॉर्म्युला</span> वापरा.</h1>
 <div class="card" style="text-align:center;padding:50px 30px;border-color:var(--amber)">
  <div style="font:800 52px/1.5 Poppins">मासिक युनिट्स <span class="a">÷ 120</span></div>
  <div style="font:800 52px/1.5 Poppins">= लागणारे <span class="a">kW</span></div>
  <div style="height:2px;background:rgba(255,255,255,.15);margin:30px 0"></div>
  <div style="font:700 40px Poppins;opacity:.9">उदा. 360 ÷ 120 = <span class="a">3 kW</span></div>
 </div>
 <div class="ans" style="margin-top:34px">कारण महाराष्ट्रात 1 kW सोलर साधारण <b class="a">110–130 युनिट्स</b> प्रति महिना वीज तयार करतो.</div>
</div>''')

sz = [('120', '1 kW', '100'), ('240', '2 kW', '200'), ('360', '3 kW', '300'), ('600', '5 kW', '500'), ('1200+', '10 kW+', '1000+')]
trs = ''.join(f'<tr><td>{u}</td><td class="r">{k}</td><td>~{a}</td></tr>' for u, k, a in sz)
page(4, 4, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:80px;margin:20px 0 36px">झटपट<br><span class="r">अंदाज तक्ता</span></h1>
 <div class="card" style="padding:16px 34px">
 <table style="width:100%;border-collapse:collapse;text-align:center;font:800 40px Poppins">
  <tr style="font:700 26px/1.3 Poppins;opacity:.7"><td style="padding:20px 0">मासिक युनिट्स</td><td>सोलर क्षमता</td><td>छतावरील जागा<br>(चौ. फूट)</td></tr>
  {trs.replace('<td', '<td style="padding:20px 0;border-top:2px solid #eee"')}
 </table></div>
 <div class="note" style="margin-top:24px">* अंदाजे आकडे. 10 kW+ सोसायटी व उद्योगांसाठी. अचूक क्षमता साइट पाहणीनंतरच ठरते.</div>
</div>''')

cta(4, 'अंदाज झाला,<br>आता अचूक हिशोब.', 'तुमचं वीज बिल घेऊन या.',
    'छत, सावली आणि वीज वापर पाहून आम्ही तुमच्यासाठी योग्य क्षमतेची सिस्टम सुचवतो.')

# =====================================================================
# Carousel 05: PM Surya Ghar subsidy
# =====================================================================
COIN = '''<svg viewBox="0 0 400 400" style="position:absolute;right:-40px;top:720px;width:470px">
<defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD966"/><stop offset="1" stop-color="#E08A00"/></linearGradient></defs>
<ellipse cx="200" cy="330" rx="150" ry="34" fill="#B36B00"/><rect x="50" y="290" width="300" height="40" fill="#C97A00"/><ellipse cx="200" cy="290" rx="150" ry="34" fill="#FFC233"/>
<ellipse cx="200" cy="262" rx="150" ry="34" fill="#B36B00"/><rect x="50" y="222" width="300" height="40" fill="#C97A00"/><ellipse cx="200" cy="222" rx="150" ry="34" fill="#FFC233"/>
<circle cx="200" cy="120" r="115" fill="url(#cg)" stroke="#FFE7A3" stroke-width="8"/>
<text x="200" y="168" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="150" fill="#14171C">₹</text></svg>'''
page(5, 1, 'dark', f'''
{COIN}
<div class="wrap" style="top:225px">
 <span class="chip">PM सूर्य घर योजना</span>
 <div style="font:800 200px/1.15 Poppins;color:var(--amber);margin-top:30px;letter-spacing:-4px">₹78,000</div>
 <h1 style="font-size:84px">पर्यंत अनुदान<br>तुमच्या छतावरील<br>सोलरसाठी.</h1>
</div>
<div class="wrap" style="top:1060px;right:500px;font:700 38px/1.45 Poppins">तुम्ही पात्र आहात का?<br><span class="a">पुढे वाचा.</span></div>
''')

bars = [('1 kW', '₹30,000', 38), ('2 kW', '₹60,000', 77), ('3 kW आणि अधिक', '₹78,000', 100)]
bh = ''.join(f'''<div style="margin-bottom:34px"><div style="display:flex;justify-content:space-between;font:800 40px Poppins;margin-bottom:12px"><span>{k}</span><span class="r">{v}</span></div>
<div style="height:46px;background:#E7E2DA;border-radius:23px;overflow:hidden"><div style="height:100%;width:{p}%;background:linear-gradient(90deg,#FFB400,#E03A2F);border-radius:23px"></div></div></div>''' for k, v, p in bars)
page(5, 2, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:82px;margin:20px 0 40px">किती अनुदान<br><span class="r">मिळतं?</span></h1>
 <div class="card" style="padding:44px 40px 14px">{bh}</div>
 <div class="ans" style="margin-top:30px">घरगुती (Residential) वीज ग्राहकांसाठी केंद्र सरकारचं अनुदान. ₹78,000 ही कमाल मर्यादा आहे.</div>
</div>''')

elig = ['स्वतःचं घर आणि सोलरसाठी योग्य छत', 'स्वतःच्या नावावर वैध घरगुती वीज कनेक्शन', 'सोलरसाठी याआधी इतर कोणतंही अनुदान न घेतलेलं']
el = ''.join(f'<div style="display:flex;gap:22px;align-items:flex-start;margin-bottom:40px"><span style="flex:none;width:56px;height:56px;border-radius:50%;background:var(--amber);color:var(--ink);display:flex;align-items:center;justify-content:center;font:800 32px Poppins">✔</span><span style="font:700 40px/1.45 Poppins">{e}</span></div>' for e in elig)
page(5, 3, 'dark', f'''
<div class="wrap" style="top:225px">
 <h1 style="font-size:84px;margin-bottom:40px">कोण <span class="a">पात्र</span> आहे?</h1>
 {el}
 <div class="card" style="margin-top:56px;padding:44px;border-color:var(--amber)">
  <div class="lbl">सोसायटीसाठीही</div>
  <div class="q" style="margin-top:8px">गृहनिर्माण संस्था / RWA</div>
  <div class="ans">कॉमन सुविधांसाठी ₹18,000 प्रति kW अनुदान (500 kW पर्यंत).</div>
 </div>
</div>''')

steps = ['pmsuryaghar.gov.in वर नोंदणी करा', 'अर्ज करा, महावितरणची मंजुरी मिळवा', 'नोंदणीकृत विक्रेत्याकडून सोलर बसवा', 'नेट मीटर बसवून तपासणी पूर्ण करा', 'अनुदान थेट बँक खात्यात जमा']
st = ''.join(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:24px"><span style="flex:none;width:76px;height:76px;border-radius:22px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 40px Poppins">{i}</span><span style="font:700 36px/1.4 Poppins">{s}</span></div>' for i, s in enumerate(steps, 1))
page(5, 4, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:82px;margin:20px 0 40px">अर्ज कसा<br><span class="r">करायचा?</span></h1>
 <div class="card" style="padding:44px 40px 20px">{st}</div>
 <div class="note" style="margin-top:26px">* योजनेचे नियम बदलू शकतात. अधिकृत माहितीसाठी pmsuryaghar.gov.in पाहा.</div>
</div>''')

cta(5, 'अनुदानाचा<br>पूर्ण फायदा घ्या.', 'योग्य सिस्टम + योग्य प्रक्रिया.',
    'पात्रता, सिस्टमची क्षमता आणि अर्ज प्रक्रियेबद्दल माहितीसाठी आमच्याशी संपर्क करा.')

# =====================================================================
# Carousel 06: Solar myths vs facts
# =====================================================================
CLOUD = '''<svg viewBox="0 0 460 420" style="position:absolute;right:20px;top:620px;width:470px">
<g transform="translate(300 110)">''' + RAYS.replace('FILL', '#FFB400').replace('-190', '-150').replace('height="46"', 'height="34"') + '''<circle r="85" fill="#FFB400"/></g>
<path d="M95 270c-45 0-75-32-75-70s32-70 75-68c12-48 55-80 105-80 52 0 95 34 106 82 44 2 76 34 76 70 0 38-32 66-76 66z" fill="#E9ECF1"/>
<g stroke="#8fb4e8" stroke-width="10" stroke-linecap="round"><path d="M110 300l-14 40M180 300l-14 40M250 300l-14 40M320 300l-14 40M145 355l-10 30M215 355l-10 30M285 355l-10 30"/></g>
</svg>'''
page(6, 1, 'dark', f'''
{CLOUD}
<div style="position:absolute;left:64px;top:1010px;transform:rotate(-6deg);border:7px solid var(--red);color:#ff5a4e;border-radius:18px;padding:6px 30px;font:800 56px Poppins">खरं की खोटं?</div>
<div class="wrap" style="top:225px">
 <span class="chip">सोलरबद्दलचे गैरसमज</span>
 <h1 style="font-size:124px;margin-top:30px">पावसाळ्यात<br>सोलर <span class="a">बंद</span><br>पडतो?</h1>
</div>
''')

def myth(m, f):
    return f'''<div class="card" style="margin-bottom:44px;padding:46px 40px">
<div style="display:flex;gap:18px;align-items:center"><span style="flex:none;background:var(--red);color:#fff;border-radius:12px;padding:2px 16px;font:800 26px Poppins">गैरसमज</span><span style="font:800 40px/1.35 Poppins;text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:4px;opacity:.75">{m}</span></div>
<div style="display:flex;gap:18px;align-items:flex-start;margin-top:30px"><span style="flex:none;background:#2FA84F;color:#fff;border-radius:12px;padding:2px 16px;font:800 26px Poppins;margin-top:6px">सत्य</span><span style="font:700 36px/1.5 Poppins">{f}</span></div></div>'''
page(6, 2, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:78px;margin:20px 0 34px">गैरसमज <span class="r">1 आणि 2</span></h1>
 {myth('पावसाळ्यात सोलर वीज देत नाही.', 'ढगाळ हवामानात उत्पादन कमी होतं, पण थांबत नाही. बचतीचा हिशोब वर्षभराच्या सरासरीवर होतो.')}
 {myth('सोलरला खूप देखभाल लागते.', 'हलणारे भाग नसतात. धुळीनुसार दर 2–3 आठवड्यांनी पाण्याने स्वच्छता पुरेशी.')}
</div>''')

page(6, 3, 'dark', f'''
<div class="wrap" style="top:225px">
 <h1 style="font-size:78px;margin:0 0 34px">गैरसमज <span class="a">3 आणि 4</span></h1>
 {myth('पॅनेलमुळे छत गळतं.', 'योग्य स्ट्रक्चर आणि वॉटरप्रूफिंगसह बसवल्यास छताला कोणताही धोका नाही.')}
 {myth('सोलर फक्त श्रीमंतांसाठी आहे.', 'अनुदान आणि वीज बचतीमुळे साधारण 4–6 वर्षांत गुंतवणूक वसूल होते.')}
</div>''')

chk = ['ISO प्रमाणपत्र', 'अनेक वर्षांचा अनुभव', 'दर्जेदार पॅनेल आणि इन्व्हर्टर', 'स्पष्ट लेखी वॉरंटी', 'विक्रीनंतरची सेवा']
ck = ''.join(f'<div style="display:flex;gap:20px;align-items:center;margin-bottom:20px"><span style="flex:none;width:50px;height:50px;border-radius:14px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 28px Poppins">✔</span><span style="font:700 36px Poppins">{c}</span></div>' for c in chk)
page(6, 4, 'light', f'''
<div class="wrap" style="top:225px">
 <div class="rule"></div>
 <h1 style="font-size:76px;margin:20px 0 30px">खरा फरक पडतो<br><span class="r">इंस्टॉलर निवडताना.</span></h1>
 <div class="card" style="padding:36px 40px 18px"><div class="lbl" style="margin-bottom:24px">निवडण्याआधी हे तपासा</div>{ck}</div>
 <div style="margin-top:34px;background:var(--ink);color:#fff;border-radius:28px;padding:28px 36px;font:700 32px/1.45 Poppins">Enermax Systems: <span class="a">ISO 9001:2015 प्रमाणित</span> • 2004 पासून सोलर अनुभव</div>
</div>''')

cta(6, 'गैरसमज बाजूला,<br>बचत सुरू.', 'आधी सत्य जाणून घ्या, मग निर्णय घ्या.',
    'सोलरबद्दल तुमच्या मनात कोणतीही शंका असेल, तर आमच्या तज्ञांशी थेट बोला.')

(D / 'render-list.json').write_text(json.dumps(RENDER))
print(len(RENDER), 'slides')
