# Generates the 5 Enermax Systems carousel slides (1080x1350) as HTML.
import pathlib
D = pathlib.Path(__file__).parent

CSS = """
@font-face{font-family:Poppins;font-weight:800;src:url(fonts/poppins-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
@font-face{font-family:Poppins;font-weight:800;src:url(fonts/poppins-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:Poppins;font-weight:700;src:url(fonts/poppins-devanagari-600-normal.woff2);unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
@font-face{font-family:Poppins;font-weight:700;src:url(fonts/poppins-latin-600-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:Poppins;font-weight:600;src:url(fonts/poppins-devanagari-600-normal.woff2);unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
@font-face{font-family:Poppins;font-weight:600;src:url(fonts/poppins-latin-600-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F}
:root{--red:#E03A2F;--ink:#14171C;--paper:#F4F1EC;--amber:#FFB400}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:Poppins,sans-serif;position:relative;overflow:hidden}
.dark{background:radial-gradient(ellipse at 85% 10%,#2a2320 0%,var(--ink) 55%);color:#fff}
.light{background:var(--paper);color:var(--ink)}
.red{background:linear-gradient(160deg,#E8453A,#B82A21);color:#fff}
.logo{position:absolute;left:64px;top:56px;height:96px;background:#F4F1EC;border-radius:20px;padding:6px 14px;display:flex;align-items:center}
.logo img{height:80px;mix-blend-mode:multiply}
.pg{position:absolute;right:64px;top:80px;font:600 28px Poppins;opacity:.6;letter-spacing:2px}
.foot{position:absolute;left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;align-items:center;font:600 26px Poppins;opacity:.85}
.swipe{display:flex;align-items:center;gap:14px;font:700 30px Poppins}
.swipe svg{width:64px}
h1{font-weight:800;line-height:1.28}
.acc-a{color:var(--amber)}.acc-r{color:var(--red)}
.rule{width:96px;height:8px;background:var(--red);border-radius:4px}
"""

LOGO = '<div class="logo"><img src="logo.jpg"></div>'
LOGO_CLEAR = '<div class="logo" style="background:none;padding:0"><img src="logo-clear.png" style="mix-blend-mode:normal"></div>'
def page(n, cls, body, foot=True, dark=False):
    arrow = '<svg viewBox="0 0 64 24" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h58M48 3l12 9-12 9"/></svg>'
    f = f'<div class="foot"><span>enermaxsolar.site</span>' + (f'<span class="swipe">पुढे स्वाइप करा {arrow}</span>' if n < 5 else '<span>नाशिक • महाराष्ट्र</span>') + '</div>' if foot else ''
    html = f'<!DOCTYPE html><html lang="mr"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{LOGO_CLEAR if cls=='light' else LOGO}<div class="pg">0{n}/05</div>{body}{f}</body></html>'
    (D / f'slide{n}.html').write_text(html, encoding='utf-8')

SUN = '''<svg viewBox="-200 -200 400 400" style="position:absolute;right:-300px;top:100px;width:680px;opacity:.85">
<defs><radialGradient id="g"><stop offset="0" stop-color="#FFD34D"/><stop offset="1" stop-color="#F08A1C"/></radialGradient></defs>
%s<circle r="105" fill="url(#g)"/><circle r="125" fill="none" stroke="#FFB400" stroke-opacity=".35" stroke-width="6"/></svg>'''
rays = ''.join(f'<rect x="-6" y="-190" width="12" height="46" rx="6" fill="#FFB400" transform="rotate({a})"/>' for a in range(0,360,20))
SUN = SUN % rays

ROOF = '''<svg viewBox="0 0 1080 420" style="position:absolute;left:0;bottom:130px;width:1080px">
<polygon points="0,420 0,250 540,40 1080,250 1080,420" fill="#2a2f38"/>
<polygon points="0,250 540,40 1080,250 1080,280 540,80 0,280" fill="#3a404b"/>
<g transform="translate(250 130) skewY(-18)">%s</g>
<g transform="translate(560 -12) skewY(18)">%s</g>
</svg>'''
def panels(cols, rows):
    out=''
    for r in range(rows):
        for c in range(cols):
            out+=f'<rect x="{c*118}" y="{r*88}" width="110" height="80" rx="6" fill="#16315a" stroke="#8fb4e8" stroke-width="3"/><path d="M{c*118+55} {r*88}v80M{c*118} {r*88+40}h110" stroke="#8fb4e8" stroke-opacity=".5" stroke-width="2"/>'
    return out
ROOF = ROOF % (panels(3,2), panels(3,2))

# ---- Slide 1: hook
page(1,'dark', f'''
{SUN}
<div style="position:absolute;left:64px;top:230px;width:760px">
 <div style="display:inline-block;background:var(--red);padding:6px 26px;border-radius:40px;font:700 30px Poppins">रूफटॉप सोलर • नाशिक</div>
 <h1 style="font-size:136px;margin-top:34px;white-space:nowrap">तुमचं<br>छत <span class="acc-a">आता</span><br>वीज बनवेल.</h1>
</div>
<div style="position:absolute;left:64px;top:980px;width:800px;font:700 46px/1.5 Poppins">वाढत्या वीज बिलाला द्या<br><span class="acc-a">सूर्यऊर्जेचं उत्तर.</span></div>
''')

# ---- Slide 2: how it works
def icon(kind):
    s='fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
    return {
     'panel':f'<svg viewBox="0 0 64 64" {s}><path d="M8 18h48l-6 30H14z"/><path d="M22 18l-3 30M38 18l-1 30M10 33h44"/></svg>',
     'inv':f'<svg viewBox="0 0 64 64" {s}><rect x="10" y="10" width="44" height="44" rx="6"/><path d="M20 38c4-10 8-10 12 0s8 10 12 0"/></svg>',
     'home':f'<svg viewBox="0 0 64 64" {s}><path d="M8 32L32 10l24 22M16 28v26h32V28"/><path d="M36 30l-6 10h8l-6 10"/></svg>',
     'meter':f'<svg viewBox="0 0 64 64" {s}><circle cx="32" cy="32" r="22"/><path d="M32 32l9-12M20 40h24"/></svg>'}[kind]
steps=[('panel','सौर पॅनेल','सूर्यप्रकाशातून वीज (DC) तयार करतात'),
       ('inv','इन्व्हर्टर','DC वीज वापरण्यायोग्य AC वीजेत बदलतो'),
       ('home','तुमचा वापर','घर, सोसायटी किंवा कारखान्यात वीज वापरली जाते'),
       ('meter','नेट मीटरिंग','उरलेली वीज ग्रिडला जाते; बिलात त्याचं क्रेडिट मिळतं')]
rows=''.join(f'''<div style="display:flex;align-items:center;gap:34px;margin-bottom:58px;position:relative">
 <div style="width:128px;height:128px;border-radius:32px;background:var(--red);padding:30px;flex:none">{icon(k)}</div>
 <div><div style="font:800 48px/1.3 Poppins"><span class="acc-r">{"०१०२०३०४"[2*i:2*i+2]}</span> {t}</div><div style="font:600 30px/1.5 Poppins;opacity:.75;margin-top:6px">{d}</div></div></div>''' for i,(k,t,d) in enumerate(steps))
page(2,'light', f'''
<div style="position:absolute;left:64px;top:230px;right:64px">
 <div class="rule"></div>
 <h1 style="font-size:92px;margin:22px 0 44px">सोलर कसं<br><span class="acc-r">काम करतं?</span></h1>
 {rows}
</div>''')

# ---- Slide 3: benefits
ben=[('वीज बिलात मोठी बचत','सूर्यप्रकाश मोफत — दर महिन्याला बिल कमी'),
     ('२५ वर्षांपर्यंत टिकाऊ पॅनेल','एकदा गुंतवणूक, दीर्घकाळ फायदा'),
     ('सरकारी अनुदान योजना','पात्र घरगुती ग्राहकांसाठी PM सूर्य घर योजना'),
     ('नेट मीटरिंगची सुविधा','अतिरिक्त वीज ग्रिडला द्या, क्रेडिट मिळवा'),
     ('पर्यावरणाला हातभार','स्वच्छ ऊर्जा, कमी कार्बन उत्सर्जन')]
b=''.join(f'''<div style="display:flex;gap:30px;align-items:center;padding:27px 0;border-bottom:2px solid rgba(255,255,255,.14)">
 <div style="font:800 92px/1 Poppins;color:var(--amber);width:96px;flex:none">{n}</div>
 <div><div style="font:800 44px/1.3 Poppins">{t}</div><div style="font:600 28px/1.4 Poppins;opacity:.7">{d}</div></div></div>''' for n,(t,d) in zip('१२३४५',ben))
page(3,'dark', f'''
<div style="position:absolute;left:64px;top:240px;right:64px">
 <h1 style="font-size:86px;margin-bottom:14px">छतावर सोलर,<br><span class="acc-a">५ मोठे फायदे</span></h1>
 {b}
</div>''')

# ---- Slide 4: for whom + trust
cards=[('home','घरांसाठी','वीज बिलात थेट बचत'),('inv','सोसायटीसाठी','कॉमन एरियाचा वीज खर्च कमी'),('panel','उद्योगांसाठी','उत्पादन खर्च कमी, ग्रीन इमेज')]
c=''.join(f'''<div style="background:#fff;border-radius:36px;padding:44px 20px;width:305px;box-shadow:0 14px 40px rgba(20,23,28,.10);text-align:center">
 <div style="width:112px;height:112px;margin:0 auto 22px;border-radius:30px;background:var(--red);padding:26px">{icon(k)}</div>
 <div style="font:800 38px/1.3 Poppins">{t}</div><div style="font:600 26px/1.45 Poppins;opacity:.72;margin-top:10px">{d}</div></div>''' for k,t,d in cards)
stat=lambda n,l:f'<div style="text-align:center"><div style="font:800 60px/1.1 Poppins;color:var(--amber)">{n}</div><div style="font:600 26px Poppins;opacity:.9">{l}</div></div>'
page(4,'light', f'''
<div style="position:absolute;left:64px;top:215px;right:64px">
 <div class="rule"></div>
 <h1 style="font-size:76px;margin:22px 0 14px">घर. सोसायटी. उद्योग.<br><span class="acc-r">सगळ्यांसाठी सोलर.</span></h1>
 <div style="font:600 32px/1.4 Poppins;opacity:.75;margin-bottom:40px">B2C आणि B2B — प्रत्येक गरजेनुसार सोलर प्रणाली</div>
 <div style="display:flex;gap:24px">{c}</div>
 <div style="margin-top:80px;background:var(--ink);color:#fff;border-radius:36px;padding:36px 20px;display:flex;justify-content:space-around">
  {stat('२००४','पासून अनुभव')}{stat('ISO 9001','२०१५ प्रमाणित')}{stat('महाराष्ट्र','सर्वत्र सेवा')}</div>
</div>''')

# ---- Slide 5: CTA
page(5,'red', foot=False, body=f'''
<svg viewBox="-200 -200 400 400" style="position:absolute;right:-160px;top:-120px;width:620px;opacity:.22">{rays.replace('#FFB400','#fff')}<circle r="105" fill="#fff"/></svg>
<div style="position:absolute;left:64px;top:290px;right:64px">
 <h1 style="font-size:118px">तुमचं छत<br>वाट पाहतंय.</h1>
 <div style="font:800 52px/1.3 Poppins;margin-top:20px;color:#FFE08A">आजच सोलरकडे वळा.</div>
 <div style="font:600 32px/1.5 Poppins;margin-top:18px;max-width:900px">तुमच्या घरासाठी, सोसायटीसाठी किंवा उद्योगासाठी योग्य सोलर सोल्यूशन जाणून घ्या.</div>
 <div style="display:inline-block;margin-top:46px;background:#fff;color:var(--red);font:800 46px Poppins;padding:18px 56px;border-radius:80px">आजच चौकशी करा →</div>
 <div style="margin-top:70px;background:rgba(20,23,28,.88);border-radius:32px;padding:34px 40px;font:600 31px/1.6 Poppins">
  <div>📞 <b style="font-family:Poppins;font-weight:600;font-size:34px">+91 9607911281</b></div>
  <div>🌐 <b style="font-family:Poppins;font-weight:600;font-size:34px">enermaxsolar.site</b></div>
  <div>📍 प्लॉट नं. M-76, MIDC अंबड, नाशिक – ४२२०१०</div>
  <div style="color:var(--amber);margin-top:6px">✔ ISO 9001:2015 प्रमाणित • २००४ पासून</div></div>
</div>''')
