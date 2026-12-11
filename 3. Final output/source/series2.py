# Carousels 07-12: persuasion-led posts for Enermax Systems.
# Reuses helpers from series.py (importing it also regenerates 02-06 HTML).
import json
import series as S
from series import page, cta, check, RAYS, D

S.RENDER.clear()

def ico(kind, color='#fff'):
    s = f'fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
    return {
        'lift': f'<svg viewBox="0 0 64 64" {s}><rect x="12" y="6" width="40" height="52" rx="4"/><path d="M32 6v52M22 26l-4 5h8zM42 31l-4-5-4 5"/></svg>',
        'pump': f'<svg viewBox="0 0 64 64" {s}><path d="M32 8c-9 13-16 21-16 30a16 16 0 0032 0c0-9-7-17-16-30z"/><path d="M25 40a7 7 0 007 7"/></svg>',
        'bulb': f'<svg viewBox="0 0 64 64" {s}><path d="M32 6a18 18 0 00-10 33v7h20v-7A18 18 0 0032 6z"/><path d="M24 54h16"/></svg>',
        'cam': f'<svg viewBox="0 0 64 64" {s}><rect x="8" y="18" width="36" height="24" rx="4"/><path d="M44 26l12-6v20l-12-6M20 42v12"/></svg>',
        'sun': f'<svg viewBox="0 0 64 64" {s}><circle cx="32" cy="32" r="11"/><path d="M32 6v8M32 50v8M6 32h8M50 32h8M14 14l6 6M44 44l6 6M14 50l6-6M44 20l6-6"/></svg>',
        'bolt': f'<svg viewBox="0 0 64 64" {s}><path d="M36 6L14 36h16l-4 22 24-32H34z"/></svg>',
        'roof': f'<svg viewBox="0 0 64 64" {s}><path d="M6 40l10-18h32l10 18zM6 40v14h52V40"/><path d="M24 22l-4 18M40 22l4 18"/></svg>',
        'down': f'<svg viewBox="0 0 64 64" {s}><path d="M8 14l18 18 10-10 20 22"/><path d="M42 44h14V30"/></svg>',
        'rupee': f'<svg viewBox="0 0 64 64" {s}><circle cx="32" cy="32" r="26"/><path d="M22 20h20M22 29h20M30 20c8 0 8 13 0 13h-8l14 13"/></svg>',
    }[kind]

def tile(k, t, light=True):
    bg = '#fff' if light else 'rgba(255,255,255,.06)'
    return (f'<div style="background:{bg};border-radius:32px;padding:34px 28px;box-shadow:0 14px 40px rgba(20,23,28,.08);display:flex;gap:24px;align-items:center">'
            f'<div style="flex:none;width:96px;height:96px;border-radius:26px;background:var(--red);padding:20px">{ico(k)}</div>'
            f'<div style="font:800 38px/1.3 Poppins">{t}</div></div>')

def bullets(items, mark, size=38, gap=30, color='var(--red)', fg='#fff'):
    return ''.join(
        f'<div style="display:flex;gap:22px;align-items:flex-start;margin-bottom:{gap}px">'
        f'<span style="flex:none;width:56px;height:56px;border-radius:16px;background:{color};color:{fg};display:flex;align-items:center;justify-content:center;font:800 30px Poppins;margin-top:4px">{mark}</span>'
        f'<span style="font:700 {size}px/1.45 Poppins">{t}</span></div>' for t in items)

def numbered(items, size=36):
    return ''.join(
        f'<div style="display:flex;gap:26px;align-items:flex-start;margin-bottom:30px">'
        f'<span style="flex:none;width:72px;height:72px;border-radius:22px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 38px Poppins">{i}</span>'
        f'<span style="font:700 {size}px/1.45 Poppins;padding-top:6px">{t}</span></div>' for i, t in enumerate(items, 1))

def head(txt, size=80, light=True, top=225):
    rule = '<div class="rule"></div>' if light else ''
    m = '20px' if light else '0'
    return f'<div class="wrap" style="top:{top}px">{rule}<h1 style="font-size:{size}px;margin:{m} 0 40px">{txt}</h1>'

# =====================================================================
# 07  Rent vs ownership (loss aversion + reframing)
# =====================================================================
def mini_bill(amount, rot, x, y, z):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:{z};width:360px;transform:rotate({rot}deg);background:#fff;color:var(--ink);border-radius:22px;padding:28px;box-shadow:0 24px 50px rgba(0,0,0,.45)">'
            '<div style="display:flex;justify-content:space-between;align-items:center"><span style="font:800 32px Poppins">वीज बिल</span>'
            '<span style="width:46px;height:46px;border-radius:50%;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 26px Poppins">⚡</span></div>'
            '<div style="height:9px;background:#eee;border-radius:5px;margin:20px 0 12px;width:75%"></div><div style="height:9px;background:#eee;border-radius:5px;width:55%"></div>'
            f'<div style="margin-top:20px;background:#FFF1CC;border:4px solid var(--amber);border-radius:14px;padding:10px 16px;display:flex;justify-content:space-between;font:800 30px Poppins"><span>देय रक्कम</span><span class="r">{amount}</span></div></div>')

page(7, 1, 'dark', f'''
{mini_bill('₹3,000', 10, 640, 760, 1)}{mini_bill('₹3,000', -4, 600, 850, 2)}{mini_bill('₹3,000', -14, 560, 950, 3)}
<div class="wrap" style="top:225px">
 <span class="chip">वीज बिलाचं कटू सत्य</span>
 <h1 style="font-size:100px;margin-top:30px">तुम्ही अजून<br>25 वर्षं विजेचं<br><span class="a">'भाडं'</span> भरणार?</h1>
</div>
<div class="wrap" style="top:1000px;right:560px;font:700 36px/1.45 Poppins">दर महिन्याचं बिल म्हणजे<br><span class="a">कधीच न संपणारं भाडं.</span></div>
''')

rows7 = [('₹1,500', '₹4.5 लाख'), ('₹3,000', '₹9 लाख'), ('₹5,000', '₹15 लाख'), ('₹10,000', '₹30 लाख')]
t7 = ''.join(f'<tr><td style="padding:24px 0;border-top:2px solid #eee">{a}</td><td style="padding:24px 0;border-top:2px solid #eee" class="r">{b}</td></tr>' for a, b in rows7)
page(7, 2, 'light', head('तुमचं बिल<br><span class="r">× 25 वर्षं</span> = ?', 82) + f'''
 <div class="card" style="padding:16px 40px">
 <table style="width:100%;border-collapse:collapse;text-align:center;font:800 48px Poppins">
  <tr style="font:700 28px Poppins;opacity:.7"><td style="padding:20px 0">मासिक वीज बिल</td><td>25 वर्षांत एकूण खर्च</td></tr>{t7}
 </table></div>
 <div class="note" style="margin-top:26px">* वीज दरवाढ न धरता केलेला साधा हिशोब. दरवाढ धरल्यास आकडा याहून मोठा.</div>
</div>''')

def col(title, items, good, dark):
    bg = 'rgba(255,255,255,.06)' if dark else '#fff'
    bd = 'var(--amber)' if good else 'rgba(255,255,255,.14)'
    mk = check(True) if good else check(False)
    li = ''.join(f'<div style="display:flex;gap:14px;margin-top:30px;font:700 34px/1.4 Poppins"><span style="flex:none">{mk}</span><span>{t}</span></div>' for t in items)
    return f'<div style="flex:1;background:{bg};border:3px solid {bd};border-radius:30px;padding:44px 30px"><div style="font:800 40px Poppins;color:{"var(--amber)" if good else "#fff"}">{title}</div>{li}</div>'
page(7, 3, 'dark', head('भाडं विरुद्ध<br><span class="a">मालकी</span>', 92, light=False) + f'''
 <div style="display:flex;gap:24px">
  {col('वीज बिल = भाडं', ['दरवर्षी वाढणारे वीज दर', 'कधीच न संपणारा खर्च', 'शेवटी हातात काहीच नाही'], False, True)}
  {col('सोलर = मालकी', ['एकदाच गुंतवणूक', '25 वर्षांपर्यंत स्वतःची वीज', 'दरवाढीपासून संरक्षण'], True, True)}
 </div>
 <div style="font:700 42px/1.5 Poppins;margin-top:64px">प्रश्न खर्चाचा नाही.<br>प्रश्न आहे — <span class="a">पैसा कुठे जातोय?</span></div>
</div>''')

flow = ''.join(f'''<div style="text-align:center;flex:1"><div style="width:130px;height:130px;margin:0 auto;border-radius:34px;background:var(--red);padding:28px">{ico(k)}</div><div style="font:800 34px/1.3 Poppins;margin-top:18px">{t}</div></div>''' + ('<div style="font:800 60px Poppins;color:var(--red);padding-top:30px">→</div>' if i < 2 else '') for i, (k, t) in enumerate([('sun', 'छतावर सोलर'), ('down', 'बिल कमी'), ('rupee', 'बचत खिशात')]))
page(7, 4, 'light', head('बचत हाच<br><span class="r">तुमचा परतावा.</span>', 84) + f'''
 <div class="card" style="padding:70px 30px;display:flex;align-items:flex-start">{flow}</div>
 <div class="card" style="margin-top:44px;padding:50px 40px;text-align:center"><div style="font:800 46px/1.4 Poppins">साधारण <span class="r">4–6 वर्षांत</span> गुंतवणूक वसूल</div>
 <div class="ans">त्यानंतर दर महिन्याची बचत — थेट तुमच्या खिशात.</div></div>
</div>''')
cta(7, 'भाडं थांबवा,<br>मालक व्हा.', 'तुमच्या छतावर, तुमची स्वतःची वीज.',
    '2004 पासून महाराष्ट्रात घर, सोसायटी आणि उद्योगांसाठी रूफटॉप सोलर.')

# =====================================================================
# 08  Housing society (shared pain + empower the committee member)
# =====================================================================
win = ''.join(f'<rect x="{60+c*62}" y="{150+r*58}" width="38" height="34" rx="4" fill="{"#FFB400" if (r*3+c)%4==0 else "#3a404b"}"/>' for r in range(6) for c in range(4))
pan = ''.join(f'<g transform="translate({40+i*68} 72) skewX(-18)"><rect width="60" height="44" rx="4" fill="#16315a" stroke="#8fb4e8" stroke-width="3"/><path d="M30 0v44M0 22h60" stroke="#8fb4e8" stroke-opacity=".5" stroke-width="2"/></g>' for i in range(4))
BUILDING = f'''<svg viewBox="0 0 340 520" style="position:absolute;right:60px;top:810px;width:270px">
<rect x="30" y="126" width="280" height="394" rx="10" fill="#2a2f38"/><rect x="20" y="116" width="300" height="16" rx="6" fill="#4a515e"/>
<g stroke="#9aa1ad" stroke-width="5"><path d="M60 116l-6-28M290 116l-6-28"/></g>{pan}{win}
<rect x="140" y="460" width="60" height="60" fill="#14171C"/></svg>
{S.sun(600, 790, 160, .95)}'''
page(8, 1, 'dark', f'''
{BUILDING}
<div class="wrap" style="top:225px">
 <span class="chip">हाउसिंग सोसायटीसाठी</span>
 <h1 style="font-size:112px;margin-top:30px">सोसायटीचा<br><span class="a">मेंटेनन्स</span><br>कमी करायचाय?</h1>
</div>
<div class="wrap" style="top:1000px;right:470px;font:700 38px/1.45 Poppins">उत्तर तुमच्या<br><span class="a">टेरेसवर</span> आहे.</div>
''')
page(8, 2, 'light', head('कॉमन वीज बिल<br><span class="r">कुठे जातं?</span>', 82) + f'''
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
  {tile('lift','लिफ्ट')}{tile('pump','पाण्याचे पंप')}{tile('bulb','कॉमन लाईट्स')}{tile('cam','गेट व CCTV')}
 </div>
 <div class="card" style="margin-top:34px;background:var(--ink)!important;color:#fff"><div style="font:700 36px/1.5 Poppins">हा सगळा खर्च <span class="a">प्रत्येक सदस्याच्या मेंटेनन्समधून</span> भरला जातो.</div></div>
</div>''')
f8 = numbered(['टेरेसवर सोसायटीचा सोलर', 'कॉमन वीज बिलात मोठी घट', 'सदस्यांच्या मेंटेनन्सवरचा भार कमी'], 40)
page(8, 3, 'dark', head('उपाय: टेरेसवर<br><span class="a">सोसायटीचा सोलर</span>', 82, light=False) + f'''
 {f8}
 <div class="card" style="margin-top:20px;padding:40px;border-color:var(--amber)">
  <div class="lbl">सरकारी अनुदान</div>
  <div class="q" style="margin-top:8px">PM सूर्य घर योजना</div>
  <div class="ans">गृहनिर्माण संस्थांना कॉमन सुविधांसाठी ₹18,000 प्रति kW अनुदान (500 kW पर्यंत).</div>
 </div>
</div>''')
page(8, 4, 'light', head('कमिटी मीटिंगमध्ये<br><span class="r">हे 4 प्रश्न</span> मांडा.', 78) + f'''
 <div class="card" style="padding:44px 40px 16px">{numbered(['टेरेसवर किती मोकळी, सावली नसलेली जागा आहे?', 'कॉमन मीटरचा मासिक वापर किती युनिट्स?', 'अनुदानासाठी आपली सोसायटी पात्र आहे का?', 'देखभाल आणि वॉरंटी कोण पाहणार?'], 34)}</div>
 <div class="note" style="margin-top:24px">हा स्लाइड सेव्ह करा आणि तुमच्या सोसायटी ग्रुपवर शेअर करा.</div>
</div>''')
cta(8, 'तुमची सोसायटी<br>सोलर बनवा.', 'एक निर्णय, सगळ्या सदस्यांचा फायदा.',
    'टेरेसची पाहणी, योग्य क्षमता आणि अनुदानाबद्दल माहितीसाठी आमच्याशी संपर्क करा.')

# =====================================================================
# 09  Industry / MSME (profit framing + authority)
# =====================================================================
saw = ''.join(f'<path d="M{20+i*110} 230 l0 -90 l110 90z" fill="#3a404b"/><g transform="translate({28+i*110} 214) rotate(-39)"><rect width="128" height="38" rx="3" fill="#16315a" stroke="#8fb4e8" stroke-width="3"/><path d="M42 0v38M86 0v38" stroke="#8fb4e8" stroke-opacity=".5" stroke-width="2"/></g>' for i in range(4))
FACTORY = f'''<svg viewBox="0 0 480 400" style="position:absolute;right:30px;top:820px;width:500px">
{saw}<rect x="20" y="230" width="440" height="170" fill="#2a2f38"/>
<g fill="#FFB400" opacity=".85">{''.join(f'<rect x="{50+i*100}" y="270" width="60" height="40" rx="4"/>' for i in range(4))}</g>
<rect x="200" y="330" width="80" height="70" fill="#14171C"/></svg>
{S.sun(560, 760, 190, .95)}'''
page(9, 1, 'dark', f'''
{FACTORY}
<div class="wrap" style="top:225px">
 <span class="chip">उद्योग आणि MSME साठी</span>
 <h1 style="font-size:96px;margin-top:30px">कारखान्याचं छत<br>रिकामं पडलंय?<br><span class="a">नफा पण वाया जातोय.</span></h1>
</div>
<div class="wrap" style="top:1030px;right:560px;font:700 36px/1.45 Poppins">तुमचं छत —<br><span class="a">तुमचा पॉवर प्लांट.</span></div>
''')
def why(k, t, d):
    return f'<div class="card" style="margin-bottom:26px;display:flex;gap:28px;align-items:center"><div style="flex:none;width:110px;height:110px;border-radius:28px;background:var(--red);padding:24px">{ico(k)}</div><div><div class="q" style="font-size:40px">{t}</div><div class="ans" style="margin-top:6px;font-size:30px">{d}</div></div></div>'
page(9, 2, 'light', head('उद्योगांसाठी सोलर<br><span class="r">जास्त फायदेशीर का?</span>', 72) + f'''
 {why('sun','दिवसा जास्त वापर','सोलर दिवसा वीज तयार करतो — तेव्हाच कारखान्याचा लोडही जास्त.')}
 {why('bolt','जास्त वीज दर','औद्योगिक-व्यावसायिक दर घरगुतीपेक्षा जास्त, म्हणून प्रत्येक युनिटवर जास्त बचत.')}
 {why('roof','मोठी छतं','शेड आणि गोदामांची मोठी छतं = मोठी क्षमता.')}
</div>''')
page(9, 3, 'dark', head('बचतीपलीकडचे<br><span class="a">फायदे</span>', 88, light=False) + f'''
 {bullets(['पुढच्या 25 वर्षांसाठी अंदाज लावता येणारा वीज खर्च', 'करसवलतींचा संभाव्य फायदा (Accelerated Depreciation) — तुमच्या CA चा सल्ला घ्या', 'मोठ्या ग्राहकांसमोर ग्रीन ब्रँड इमेज', 'कमी कार्बन उत्सर्जन, शाश्वत उद्योग'], '✔', 40, 56, 'var(--amber)', 'var(--ink)')}
</div>''')
stat = lambda n, l: f'<div style="text-align:center;flex:1"><div style="font:800 52px/1.2 Poppins;color:var(--amber)">{n}</div><div style="font:600 26px/1.4 Poppins;opacity:.9;margin-top:6px">{l}</div></div>'
page(9, 4, 'light', head('इंजिनिअरिंग समजणारा<br><span class="r">सोलर पार्टनर.</span>', 74) + f'''
 <div class="card" style="padding:44px 40px"><div style="font:800 44px/1.35 Poppins">Enermax Systems</div>
 <div class="ans" style="font-size:34px">सोलर इंजिनिअरिंग आणि पॉवर इलेक्ट्रॉनिक्स कंपनी — घर, सोसायटी आणि उद्योगांसाठी.</div></div>
 <div style="margin-top:34px;background:var(--ink);color:#fff;border-radius:32px;padding:40px 20px;display:flex;gap:10px">
  {stat('2004','पासून अनुभव')}{stat('ISO 9001','2015 प्रमाणित')}{stat('MIDC अंबड','नाशिक येथे कारखाना')}</div>
 <div style="margin-top:40px;border-left:10px solid var(--red);padding:10px 0 10px 34px;font:800 44px/1.4 Poppins">फक्त पॅनेल नाही —<br><span class="r">योग्य इंजिनिअरिंग.</span></div>
</div>''')
cta(9, 'विजेचा खर्च कमी,<br>नफा जास्त.', 'तुमच्या लोडनुसार, तुमच्या छतानुसार.',
    'कारखाना, गोदाम किंवा व्यावसायिक इमारतीसाठी सोलर प्रस्तावासाठी आजच संपर्क करा.')

# =====================================================================
# 10  Cheapest-quote trap (regret aversion + buyer education)
# =====================================================================
TAG = '''<svg viewBox="0 0 420 420" style="position:absolute;right:40px;top:700px;width:430px">
<g transform="rotate(-18 210 210)"><path d="M60 120h220l90 90-90 90H60a20 20 0 01-20-20V140a20 20 0 0120-20z" fill="#FFB400"/>
<circle cx="300" cy="210" r="18" fill="#14171C"/>
<text x="165" y="232" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="62" fill="#14171C">स्वस्त!</text></g>
<g transform="translate(250 270)"><path d="M70 0l70 122H0z" fill="#E03A2F" stroke="#14171C" stroke-width="6" stroke-linejoin="round"/>
<text x="70" y="104" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="80" fill="#fff">!</text></g></svg>'''
page(10, 1, 'dark', f'''
{TAG}
<div class="wrap" style="top:225px">
 <span class="chip">कोटेशन घेण्याआधी</span>
 <h1 style="font-size:112px;margin-top:30px">सर्वात <span class="a">स्वस्त</span><br>सोलर कोटेशन?<br>थांबा.</h1>
</div>
<div class="wrap" style="top:1000px;right:520px;font:700 36px/1.45 Poppins">स्वस्त आज,<br><span class="a">महाग पुढची 25 वर्षं.</span></div>
''')
page(10, 2, 'light', head('स्वस्त कोटेशनमध्ये<br><span class="r">कुठे काटछाट होते?</span>', 72) + f'''
 <div class="card" style="padding:44px 40px 14px">{bullets(['कमी दर्जाचे पॅनेल', 'पातळ, लवकर गंजणारं स्ट्रक्चर', 'स्वस्त केबल्स आणि कनेक्टर्स', 'अर्थिंग आणि लाइटनिंग संरक्षणाकडे दुर्लक्ष', 'अस्पष्ट किंवा फक्त तोंडी वॉरंटी'], '✘', 36, 30)}</div>
</div>''')
def cons(t, d):
    return f'<div class="card" style="margin-bottom:26px"><div class="q" style="font-size:42px"><span class="a">→</span> {t}</div><div class="ans">{d}</div></div>'
page(10, 3, 'dark', head('याची किंमत<br>कोण मोजतं? <span class="a">तुम्ही.</span>', 84, light=False) + f'''
 {cons('कमी वीज उत्पादन', 'अपेक्षित बचत होत नाही, गुंतवणूक वसूल व्हायला जास्त वेळ.')}
 {cons('वारंवार बिघाड', 'दुरुस्ती आणि बदलण्याचा खर्च पुन्हा तुमच्याच खिशातून.')}
 {cons('सुरक्षेचा धोका', 'खराब वायरिंग आणि अर्थिंगमुळे घर आणि कुटुंबाला धोका.')}
</div>''')
page(10, 4, 'light', head('कोटेशनची तुलना<br><span class="r">अशी करा.</span>', 82) + f'''
 <div class="card" style="padding:44px 40px 14px">{bullets(['पॅनेलचा ब्रँड आणि वॅटेज', 'इन्व्हर्टरचा ब्रँड आणि क्षमता', 'स्ट्रक्चरचं मटेरियल (उदा. GI)', 'केबल, अर्थिंग, लाइटनिंग अरेस्टर', 'लेखी वॉरंटी आणि विक्रीनंतरची सेवा'], '✔', 36, 30)}</div>
 <div class="note" style="margin-top:24px">हा चेकलिस्ट सेव्ह करा — कोटेशन घेताना उपयोगी पडेल.</div>
</div>''')
cta(10, 'स्वस्त नाही,<br>योग्य निवडा.', 'प्रत्येक घटक स्पष्ट लिहिलेलं कोटेशन मागा.',
    'ISO 9001:2015 प्रमाणित प्रक्रिया आणि 2004 पासूनचा अनुभव — तुमच्या 25 वर्षांच्या गुंतवणुकीसाठी.')

# =====================================================================
# 11  25-year timeline + cost of delay (future pacing + urgency, no fake deadlines)
# =====================================================================
SUNRISE = f'''<svg viewBox="-260 -260 520 300" style="position:absolute;left:0;right:0;margin:auto;bottom:120px;width:800px">
<defs><radialGradient id="sr"><stop offset="0" stop-color="#FFD34D"/><stop offset="1" stop-color="#F08A1C"/></radialGradient></defs>
{RAYS.replace('FILL','#FFB400').replace('-190','-215').replace('height="46"','height="40"')}<circle r="150" fill="url(#sr)"/>
<rect x="-260" y="0" width="520" height="60" fill="#14171C"/><rect x="-260" y="-2" width="520" height="6" fill="#FFB400" opacity=".6"/></svg>'''
page(11, 1, 'dark', f'''
{SUNRISE}
<div class="wrap" style="top:225px">
 <span class="chip">25 वर्षांचा हिशोब</span>
 <h1 style="font-size:140px;margin-top:30px">एक निर्णय.<br><span class="a">25 वर्षं</span> बचत.</h1>
 <div style="font:700 38px/1.45 Poppins;margin-top:24px">आज सोलर बसवलात, तर पुढे काय होतं?</div>
</div>
''')
def tl(items, dark):
    line = 'rgba(255,255,255,.2)' if dark else '#ddd'
    out = ''
    for i, (when, what, d) in enumerate(items):
        out += f'''<div style="display:flex;gap:30px;position:relative;padding-bottom:60px">
<div style="flex:none;width:44px;display:flex;flex-direction:column;align-items:center"><div style="width:44px;height:44px;border-radius:50%;background:{'var(--amber)' if dark else 'var(--red)'};border:8px solid {'#2a2320' if dark else '#fff'};box-shadow:0 0 0 3px {'var(--amber)' if dark else 'var(--red)'}"></div>
{'' if i == len(items)-1 else f'<div style="flex:1;width:4px;background:{line};margin-top:6px"></div>'}</div>
<div><div class="lbl">{when}</div><div class="q" style="margin-top:4px">{what}</div><div class="ans" style="margin-top:6px">{d}</div></div></div>'''
    return out
page(11, 2, 'light', head('सोलरचा<br><span class="r">प्रवास</span>', 86) + f'''
 {tl([('पहिला दिवस', 'छतावर वीज निर्मिती सुरू', 'सूर्य उगवला की तुमचा पॉवर प्लांट सुरू.'),
      ('पहिलं बिल', 'वीज बिलात मोठी घट', 'नेट मीटरिंगमुळे वापरलेल्या आणि दिलेल्या विजेचा हिशोब.'),
      ('पहिलं वर्ष', 'वर्षभराची बचत दिसते', 'उन्हाळा, पावसाळा, हिवाळा — सरासरी बचत.')], False)}
</div>''')
page(11, 3, 'dark', head('आणि मग<br><span class="a">खरी कमाई</span>', 86, light=False) + f'''
 {tl([('4 ते 6 वर्षे (साधारण)', 'गुंतवणूक पूर्ण वसूल', 'अनुदान, वापर आणि वीज दरांनुसार कालावधी बदलतो.'),
      ('6 ते 25 वर्षे', 'जवळपास मोफत वीज', 'फक्त नियमित स्वच्छता आणि तपासणी.'),
      ('25 वर्षांनंतरही', 'पॅनेल वीज देत राहतात', 'क्षमता हळूहळू कमी होते, पण उत्पादन थांबत नाही.')], True)}
</div>''')
page(11, 4, 'light', head('वाट पाहण्याची<br><span class="r">किंमत</span>', 86) + f'''
 <div style="font:700 40px/1.5 Poppins;margin-bottom:36px">प्रत्येक महिन्याचा उशीर = <span class="r">आणखी एक पूर्ण वीज बिल.</span></div>
 <div class="card" style="text-align:center;padding:48px 40px">
  <div class="ans" style="margin-top:0">उदा. मासिक बिल ₹3,000 असल्यास</div>
  <div style="font:800 54px/1.4 Poppins;margin-top:10px">1 वर्ष उशीर =</div>
  <div style="font:800 130px/1.15 Poppins;color:var(--red)">₹36,000</div>
  <div class="ans">चं बिल — ज्याचा मोठा भाग वाचवता आला असता.</div>
 </div>
</div>''')
cta(11, 'बचतीचं घड्याळ<br>आजच सुरू करा.', 'जितकं लवकर, तितकी जास्त बचत.',
    'तुमच्या छतासाठी योग्य सोलर सिस्टम जाणून घेण्यासाठी आजच संपर्क करा.')

# =====================================================================
# 12  "Solar is a hassle?" (remove friction, ease of process)
# =====================================================================
steps12 = ['साइट पाहणी', 'डिझाइन व कोटेशन', 'मंजुरी प्रक्रिया', 'इंस्टॉलेशन', 'कमिशनिंग व सर्व्हिस']
cl = ''.join(f'<div style="display:flex;gap:18px;align-items:center;padding:9px 0;border-bottom:2px solid #eee"><span style="flex:none;width:46px;height:46px;border-radius:50%;background:#2FA84F;color:#fff;display:flex;align-items:center;justify-content:center;font:800 26px Poppins">✔</span><span style="font:800 28px Poppins">{s}</span></div>' for s in steps12)
page(12, 1, 'dark', f'''
<div style="position:absolute;right:56px;top:745px;width:390px;transform:rotate(4deg);background:#fff;color:var(--ink);border-radius:28px;padding:30px 34px;box-shadow:0 30px 60px rgba(0,0,0,.45)">
 <div style="font:800 34px Poppins;margin-bottom:6px">सोलर प्रोजेक्ट</div>{cl}</div>
<div class="wrap" style="top:225px">
 <span class="chip">सोपी प्रक्रिया</span>
 <h1 style="font-size:108px;margin-top:30px">सोलर म्हणजे<br><span class="a">झंझट?</span><br>मुळीच नाही.</h1>
</div>
<div class="wrap" style="top:1040px;right:540px;font:700 36px/1.45 Poppins">फक्त 5 पावलं.<br><span class="a">बाकी जबाबदारी आमची.</span></div>
''')
def step(num, t, d, dark=False):
    return f'''<div class="card" style="margin-bottom:44px;padding:56px 44px"><div style="display:flex;gap:26px;align-items:center">
<span style="flex:none;width:90px;height:90px;border-radius:26px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font:800 48px Poppins">{num}</span>
<div class="q">{t}</div></div><div class="ans" style="margin-top:20px">{d}</div></div>'''
page(12, 2, 'light', head('पाऊल <span class="r">1 आणि 2</span>', 84) + f'''
 {step(1, 'संपर्क आणि साइट पाहणी', 'छत, सावली, दिशा आणि तुमचा वीज वापर यांचा अभ्यास.')}
 {step(2, 'डिझाइन आणि कोटेशन', 'तुमच्या गरजेनुसार क्षमता, आणि प्रत्येक घटक स्पष्ट लिहिलेलं कोटेशन.')}
</div>''')
page(12, 3, 'dark', head('पाऊल <span class="a">3 आणि 4</span>', 84, light=False) + f'''
 {step(3, 'मंजुरी आणि कागदपत्रं', 'नेट मीटरिंग आणि आवश्यक अर्जांची प्रक्रिया.', True)}
 {step(4, 'इंस्टॉलेशन', 'मजबूत स्ट्रक्चर, सुरक्षित वायरिंग, अर्थिंग आणि संरक्षण व्यवस्था.', True)}
</div>''')
page(12, 4, 'light', head('पाऊल <span class="r">5</span>', 84) + f'''
 {step(5, 'कमिशनिंग आणि सर्व्हिस', 'सिस्टम सुरू, वापराचं मार्गदर्शन आणि विक्रीनंतरची सेवा.')}
 <div style="background:var(--ink);color:#fff;border-radius:32px;padding:44px 40px;text-align:center">
  <div style="font:700 34px/1.4 Poppins;opacity:.85">तुम्ही फक्त एकच काम करायचं —</div>
  <div style="font:800 64px/1.3 Poppins;color:var(--amber);margin-top:8px">आम्हाला कॉल करा.</div></div>
 <div style="margin-top:40px;text-align:center;font:700 32px Poppins;color:var(--red)">✔ ISO 9001:2015 प्रमाणित • 2004 पासून अनुभव</div>
</div>''')
cta(12, 'पहिलं पाऊल —<br>फक्त एक कॉल.', 'बाकीचं आम्ही सांभाळतो.',
    'घर, सोसायटी किंवा उद्योग — तुमच्या सोलर प्रवासाची सुरुवात आजच करा.')

(D / 'render-list2.json').write_text(json.dumps(S.RENDER))
print(len(S.RENDER), 'slides')
