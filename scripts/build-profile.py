"""Build the Turkish-first, bilingual GitHub profile. Standard library only."""
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import json, copy

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
URL = 'https://github.com/berfinhazar'
LINKEDIN = 'https://www.linkedin.com/in/berfin-hazar-8355502a6/'
EMAIL = 'berfinhazar05@gmail.com'
PALETTES = {
 'dark': dict(bg='#131514', ink='#f4f0e7', muted='#a8aba4', line='#333830', accent='#ed9565', soft='#20251f'),
 'light': dict(bg='#f4f1e9', ink='#212820', muted='#626b60', line='#d9ddd0', accent='#b9582c', soft='#e6e8dc'),
}
COPY = {
 'tr': dict(hello='Merhaba, ben', field='YAPAY ZEKÂ & YAZILIM GELİŞTİRME', motto='Merakla öğreniyor, üreterek ilerliyorum.', university='Balıkesir Üniversitesi', degree='BİLGİSAYAR MÜHENDİSLİĞİ', orbit='KEŞFET · DENE · GELİŞTİR', footer='Bir fikri birlikte hayata geçirelim.', sections=['Hakkımda','Seçilmiş projeler','Teknolojiler','Katkı şehrim'], anchors=['hakkımda','seçilmiş-projeler','teknolojiler','katkı-şehrim'], typing=['Diffusion modellerini keşfediyorum','Görüntü işleme üzerine çalışıyorum','Yapay zekâ ajanları geliştiriyorum','Fikirleri çalışan sistemlere dönüştürüyorum'], intro='Merhaba, ben **Berfin**. **Balıkesir Üniversitesi Bilgisayar Mühendisliği 4. sınıf öğrencisiyim.** Yapay zekâ ve makine öğrenmesiyle ilgileniyor; özellikle **derin öğrenme, görüntü işleme ve diffusion modelleri** üzerine çalışıyorum.', about='Akademik metinlerden uydu görüntülerine, yapay zekâ ajanlarından web uygulamalarına uzanan projeler geliştiriyorum. Öğrendiklerimi uygulayarak ve sonuçları değerlendirerek ilerliyorum.', research='Araştırma odağım', applied='Uygulama alanlarım', focus1='**Üretken modeller** · Uydu görüntülerinde bulut ve gölge sentezi', focus2='**Görüntü işleme** · CNN ile tanıma ve poz analizi', focus3='**Yapay zekâ ajanları** · LangGraph, RAG ve otomasyon', focus4='**Yazılım geliştirme** · REST API, web ve kapalı alan navigasyonu', more='Diğer çalışmalarım', groups=['Diller ve uygulama geliştirme','Makine öğrenmesi ve veri','Ajanlar, otomasyon ve araçlar'], city='Her katkı bir kat daha. Son bir yıllık GitHub aktivitemin üç boyutlu şehir görünümü.', note='Gerçek GitHub verilerimden üretilir · Her gün otomatik güncellenir', contact=['Bağlantı kuralım','Merhaba de','Projelerimi keşfet']),
 'en': dict(hello="Hello, I'm", field='ARTIFICIAL INTELLIGENCE & SOFTWARE', motto='Learning with curiosity. Growing by building.', university='Balıkesir University', degree='COMPUTER ENGINEERING', orbit='EXPLORE · EXPERIMENT · BUILD', footer='Let’s bring an idea to life together.', sections=['About','Selected projects','Toolkit','Contribution city'], anchors=['about','selected-projects','toolkit','contribution-city'], typing=['Exploring diffusion models','Working with computer vision','Building AI agent workflows','Turning ideas into working systems'], intro="Hi, I'm **Berfin**, a final-year **Computer Engineering student at Balıkesir University**. I explore artificial intelligence and machine learning, with a particular interest in **deep learning, computer vision and diffusion models**.", about='My projects span academic text analysis, satellite imagery, AI agents and web applications. I learn by putting ideas into practice and evaluating the results.', research='Research interests', applied='Applied engineering', focus1='**Generative models** · Cloud and shadow synthesis in satellite imagery', focus2='**Computer vision** · CNN-based recognition and pose analysis', focus3='**AI agents** · LangGraph, RAG and automation', focus4='**Software systems** · REST APIs, web and indoor navigation', more='More experiments', groups=['Languages & application development','Machine learning & data','Agents, automation & tools'], city='Every contribution adds another floor. A three-dimensional city built from my past year of GitHub activity.', note='Generated from my actual GitHub data · Updated automatically every day', contact=['Let’s connect','Say hello','Explore my work']),
}
PROJECTS = [
 ('Cloud-Diffusion', 'Cloud Diffusion', 'Üretken görüntü modelleri', 'Generative vision', 'Güneş geometrisine göre fiziksel olarak tutarlı bulut ve gölge sentezini araştıran DiffusionSat tabanlı çalışma.', 'A DiffusionSat-based project exploring physically consistent cloud and shadow synthesis conditioned on solar geometry.', ['Python','PyTorch','DiffusionSat']),
 ('readme-loop', 'Readme Loop', 'Yapay zekâ ajanları', 'Agent workflows', 'README tutarsızlıklarını ve olası gizli bilgi sızıntılarını tespit eden, düzeltme önerilerini yeniden değerlendiren LangGraph iş akışı.', 'A LangGraph workflow that detects README drift and potential secret exposure, proposes fixes and evaluates its revisions.', ['Python','LangGraph']),
 ('Classification-Project', 'Akademik Metin Sınıflandırma', 'Doğal dil işleme', 'Natural language processing', 'Yakın disiplinli Türkçe tezlerin OCR, BERTurk ve Bi-LSTM ile otomatik sınıflandırılması.', 'Automatic classification of closely related Turkish academic theses with OCR, BERTurk and Bi-LSTM.', ['BERTurk','Bi-LSTM','OCR']),
 ('ai-news-and-jobs-automation', 'AI News & Jobs Automation', 'Uygulamalı otomasyon', 'Applied automation', 'Yapay zekâ haberlerini ve AI/ML iş ilanlarını toplayan, analiz eden ve günlük e-posta bülteni hazırlayan n8n otomasyonu.', 'An n8n workflow that collects AI news and AI/ML job listings, analyzes them and prepares a daily email newsletter.', ['n8n','LLMs','Automation']),
 ('indoor-navigation-system', 'Kapalı Alan Navigasyonu', 'Bitirme projesi', 'Graduation project', 'Kat planları ve telefon sensörleriyle, ek donanım gerektirmeden kapalı alanlarda yön bulmayı amaçlayan bitirme projesi.', 'A graduation project exploring indoor navigation with floor plans and phone sensors, without additional hardware.', ['Python','Navigation']),
 ('Spotify-Clone', 'Spotify Clone', 'Web uygulamaları', 'Full-stack development', 'Django REST ve React ile kimlik doğrulama, arama, çalma listeleri, favoriler ve oynatıcı arayüzü içeren staj projesi.', 'An internship project with Django REST and React: authentication, search, playlists, favorites and a player interface.', ['Django REST','React','Docker']),
]
MORE = [
 ('CNN-ile-Gercek-Zamanli-Rakam-Tanima','Gerçek zamanlı rakam tanıma','Real-time digit recognition'),
 ('Poz-Analiz-Calismasi','MediaPipe ve OpenCV ile poz analizi','Pose analysis with MediaPipe and OpenCV'),
 ('Clustering-Project','Akademik metinlerde anlamsal kümeleme','Semantic clustering of academic texts'),
 ('data-ai-bootcamp','Hacker News üzerinde veri analizi ve NLP','Data analysis and NLP on Hacker News'),
 ('langgraph-calismalari','LangGraph ile ajan ve iş akışı çalışmaları','LangGraph agents and workflow experiments'),
 ('baun-staj-sistemi','Yapay zekâ destekli staj yönetim sistemi','AI-assisted internship management system'),
]

def svg_start(w,h,label):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'

def hero(lang, theme, mobile):
 p=PALETTES[theme]; c=COPY[lang]; w,h=(640,710) if mobile else (1280,460)
 x=38 if mobile else 58
 s=[svg_start(w,h,'Berfin Hazar — '+c['field']), f'<defs><radialGradient id="sphere" cx=".28" cy=".22" r=".8"><stop stop-color="#ffddb3"/><stop offset=".45" stop-color="#d98a51"/><stop offset=".78" stop-color="#7d4c30"/><stop offset="1" stop-color="#2e352b"/></radialGradient><linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{p["muted"]}"/><stop offset=".3" stop-color="{p["bg"]}"/><stop offset=".55" stop-color="{p["muted"]}"/><stop offset="1" stop-color="{p["bg"]}"/></linearGradient></defs>',f'<rect width="{w}" height="{h}" rx="20" fill="{p["bg"]}"/>']
 def text(tx,ty,t,size,color=None,weight=400,family='Arial, Helvetica, sans-serif',attrs=''):
  s.append(f'<text x="{tx}" y="{ty}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color or p["ink"]}" {attrs}>{escape(t)}</text>')
 text(x,46,'BH /',18,p['accent'],700,'monospace')
 text(x+68,46,'BERFINHAZAR',14,p['muted'],500,'monospace','letter-spacing="3"')
 if mobile:
  text(x,112,c['hello'],24,p['muted']); text(x,183,'Berfin Hazar.',67,None,700,attrs='letter-spacing="-3"')
  text(x,230,c['field'],17,p['accent'],600,'monospace')
  text(x,269,c['motto'],21,p['muted'])
  cx,cy=320,445; scale=.9
 else:
  text(x,116,c['hello'],25,p['muted']); text(x,205,'Berfin Hazar.',78,None,700,attrs='letter-spacing="-4"')
  text(x,254,c['field'],18,p['accent'],600,'monospace')
  text(x,298,c['motto'],23,p['muted'])
  cx,cy=1015,220; scale=1
 s.append(f'<g transform="translate({cx} {cy}) scale({scale})">')
 # An abstract orbital sculpture: no neural network or stock illustration.
 s.append(f'<circle r="154" fill="none" stroke="{p["line"]}" stroke-width="1"/><circle r="128" fill="none" stroke="{p["line"]}" stroke-dasharray="2 10"/><path d="M-184 0H184M0 -184V184" stroke="{p["line"]}" stroke-width=".6"/>')
 s.append('<circle r="81" fill="url(#sphere)"/>')
 s.append(f'<ellipse rx="180" ry="56" transform="rotate(-32)" fill="none" stroke="url(#metal)" stroke-width="14"/><ellipse rx="180" ry="56" transform="rotate(-32)" fill="none" stroke="{p["accent"]}" stroke-opacity=".3" stroke-width="1"/>')
 s.append(f'<circle cx="-145" cy="-52" r="8" fill="{p["accent"]}"><animate attributeName="opacity" values=".6;1;.6" dur="4s" repeatCount="indefinite"/></circle><circle cx="135" cy="94" r="4" fill="{p["ink"]}"/></g>')
 by=h-54
 s.append(f'<path d="M{x} {by-30}H{w-x}" stroke="{p["line"]}"/>')
 text(x,by,c['degree'],13,p['muted'],500,'monospace','letter-spacing="1.5"')
 text(x,by+24,c['university'],17)
 if not mobile: text(1218,by+13,c['orbit'],12,p['accent'],500,'monospace','text-anchor="end"')
 s.append('</svg>'); return ''.join(s)

def button(label, active):
 bg='#cf794c' if active else '#242b24'; ink='#fff9ef'; border='#cf794c' if active else '#687160'
 return svg_start(146,42,label)+f'<rect x=".5" y=".5" width="145" height="41" rx="8" fill="{bg}" stroke="{border}"/><text x="73" y="26" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="14" font-weight="600" fill="{ink}">{escape(label)}</text></svg>'

for lang in COPY:
 for theme in PALETTES:
  for mobile in (False,True):
   (ASSETS/f'cover-{lang}-{theme}{"-mobile" if mobile else ""}.svg').write_text(hero(lang,theme,mobile))
  p=PALETTES[theme]; c=COPY[lang]
  footer=svg_start(1280,106,c['footer'])+f'<rect width="1280" height="106" rx="16" fill="{p["bg"]}"/><circle cx="48" cy="53" r="5" fill="{p["accent"]}"/><text x="640" y="49" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="24" fill="{p["ink"]}">{escape(c["footer"])}</text><text x="640" y="78" text-anchor="middle" font-family="monospace" letter-spacing="3" font-size="12" fill="{p["accent"]}">{c["orbit"]}</text></svg>'
  (ASSETS/f'closing-{lang}-{theme}.svg').write_text(footer)
 for chosen in COPY:
  (ASSETS/f'language-{chosen}-{"active" if chosen==lang else "idle"}.svg').write_text(button('Türkçe' if chosen=='tr' else 'English',chosen==lang))

def picture(prefix,lang,alt,mobile=False):
 sources=''
 if mobile:
  sources+=f'<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/{prefix}-{lang}-dark-mobile.svg">\n<source media="(max-width: 600px)" srcset="assets/{prefix}-{lang}-light-mobile.svg">\n'
 return f'<picture>\n{sources}<source media="(prefers-color-scheme: dark)" srcset="assets/{prefix}-{lang}-dark.svg">\n<img src="assets/{prefix}-{lang}-light.svg" width="100%" alt="{alt}">\n</picture>'

techs=[ [('Python','python'),('TypeScript','typescript'),('JavaScript','javascript'),('React','react'),('Django','django')], [('PyTorch','pytorch'),('scikit--learn','scikitlearn'),('OpenCV','opencv'),('NumPy','numpy'),('Pandas','pandas')], [('LangGraph','langgraph'),('n8n','n8n'),('Ollama','ollama'),('Docker','docker'),('Git','git'),('Jupyter','jupyter')] ]
for lang,c in COPY.items():
 tr=lang=='tr'
 out=['<div align="center">\n']
 for chosen in COPY:
  href=URL if chosen=='tr' else URL+'/blob/main/README.en.md'
  state='active' if chosen==lang else 'idle'
  out.append(f'<a href="{href}"><img src="assets/language-{chosen}-{state}.svg" width="146" height="42" alt="{"Türkçe" if chosen=="tr" else "English"}"></a>')
 out+=['\n<br><br>\n',picture('cover',lang,'Berfin Hazar — '+c['field'],True)]
 typing='https://readme-typing-svg.demolab.com?'+urlencode(dict(font='Fira Code',weight=500,size=17,duration=3200,pause=1200,color='CF794C',center='true',vCenter='true',width=650,height=45,lines=';'.join(c['typing'])))
 out.append(f'\n<a href="#'+c['anchors'][0]+f'"><img src="{escape(typing,quote=True)}" width="100%" alt="{escape(" · ".join(c["typing"]))}"></a>\n')
 for label,target in zip(c['contact'],[LINKEDIN,'mailto:'+EMAIL,URL+'?tab=repositories']):
  badge='https://img.shields.io/badge/'+('LinkedIn' if target==LINKEDIN else ('E--posta' if tr else 'Email') if target.startswith('mailto') else ('Projeler' if tr else 'Projects'))+'-'+label.replace(' ','_')+'-CF794C?style=for-the-badge&labelColor=242B24'
  out.append(f'<a href="{target}"><img src="{escape(badge,quote=True)}" alt="{label}"></a>')
 out.append('\n<br><br>\n'+' · '.join(f'<a href="#{anchor}">{label}</a>' for label,anchor in zip(c['sections'],c['anchors']))+'\n</div>\n')
 out += [f'\n## {c["sections"][0]}\n\n{c["intro"]}\n\n{c["about"]}\n',f'\n| {c["research"]} | {c["applied"]} |\n| :--- | :--- |\n| {c["focus1"]} | {c["focus3"]} |\n| {c["focus2"]} | {c["focus4"]} |\n',f'\n## {c["sections"][1]}\n\n<table>']
 for i,(repo,name,category_tr,category_en,desc_tr,desc_en,tags) in enumerate(PROJECTS):
  if i%2==0: out.append('<tr>')
  if not tr and repo=='Classification-Project': name='Academic Text Classification'
  if not tr and repo=='indoor-navigation-system': name='Indoor Navigation System'
  out.append(f'<td width="50%" valign="top">\n\n### {i+1:02d} / {category_tr if tr else category_en}\n**[{name} ↗]({URL}/{repo})**\n\n{desc_tr if tr else desc_en}\n\n'+ ' '.join('`'+t+'`' for t in tags)+'\n\n</td>')
  if i%2: out.append('</tr>')
 out.append('</table>\n')
 out.append(f'<details>\n<summary><b>{c["more"]}</b></summary>\n')
 out += [f'- [{tr_name if tr else en_name}]({URL}/{repo})' for repo,tr_name,en_name in MORE]
 out.append('\n</details>\n')
 out.append(f'## {c["sections"][2]}\n')
 for label,tools in zip(c['groups'],techs):
  out.append('**'+label+'**\n')
  out.append('\n'.join(f'![{name.replace("--","-")}](https://img.shields.io/badge/{name}-242B24?style=for-the-badge&logo={logo}&logoColor=E8C4A2)' for name,logo in tools)+'\n')
 out.append(f'## {c["sections"][3]}\n\n{c["city"]}\n')
 out.append(f'<picture>\n<source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/skyline-{lang}-dark.svg">\n<img src="profile-3d-contrib/skyline-{lang}-light.svg" width="100%" alt="{c["city"]}">\n</picture>\n')
 out.append(f'<p align="center"><sub>{c["note"]} · <a href="https://github.com/yoshi389111/github-profile-3d-contrib">GitHub Profile 3D Contrib</a></sub></p>\n<br>\n')
 out.append('<div align="center">\n'+picture('closing',lang,c['footer'])+'\n<br><br>\n'+f'<a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a>\n</div>\n')
 (ROOT/('README.md' if tr else 'README.en.md')).write_text('\n'.join(out))

# Custom repeating building facades. No LEGO studs; roof, side walls and windows.
def bitmap(rects):
 rows=[0]*16
 for x,y,w,h in rects:
  for yy in range(y,y+h):
   for xx in range(x,x+w): rows[yy] |= 1 << (31-xx)
 return [f'0x{n:08x}' for n in rows]
windows=bitmap([(x,y,3,3) for y in (3,10) for x in (4,11,18,25)])
roof=bitmap([(7,4,18,1),(7,11,18,1),(7,4,1,8),(24,4,1,8),(12,6,8,4)])
blank=bitmap([])
settings=[]
for lang in COPY:
 for theme,p in PALETTES.items():
  dark=theme=='dark'
  colors=['#293028','#7f9282','#627d6a','#43634d','#304c3a'] if dark else ['#edf0e7','#a9b6a2','#81967a','#617d5b','#3d5d40']
  patterns=[]
  for i,color in enumerate(colors):
   patterns.append(dict(
    top=dict(width=32,bitmap=roof if i else blank,backgroundColor=color,foregroundColor='#424f41' if not dark else '#b6c0aa'),
    left=dict(width=32,bitmap=windows if i else blank,backgroundColor=color,foregroundColor='#f0b96a'),
    right=dict(width=32,bitmap=windows if i else blank,backgroundColor=color,foregroundColor='#e4a557'),
   ))
  settings.append(dict(type='bitmap',fileName=f'skyline-{lang}-{theme}.svg',backgroundColor=p['bg'],foregroundColor=p['ink'],strongColor=p['accent'],weakColor=p['muted'],radarColor='#73977a',growingAnimation=False,contribPatterns=patterns,l10n=dict(commit='Gönderim',repo='Depo',review='İnceleme',pullreq='PR',issue='Konu',contrib='katkı') if lang=='tr' else dict(commit='Commit',repo='Repo',review='Review',pullreq='PullReq',issue='Issue',contrib='contributions')))
(ROOT/'.github/profile-3d-settings.json').write_text(json.dumps(settings,ensure_ascii=False,indent=2)+'\n')
