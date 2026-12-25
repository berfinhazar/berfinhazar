"""Build the Turkish-first, bilingual GitHub profile. Standard library only."""
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import json

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
URL = 'https://github.com/berfinhazar'
LINKEDIN = 'https://www.linkedin.com/in/berfin-hazar-8355502a6/'
EMAIL = 'berfinhazar05@gmail.com'
LANGUAGES = ('tr', 'en')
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

def language_button(label,active):
 bg='#343434' if active else '#ededed'; fg='#ffffff' if active else '#434343'
 return svg_start(90,28,label)+f'<rect width="90" height="28" rx="5" fill="{bg}"/><text x="45" y="18" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="12" font-weight="500" fill="{fg}">{label}</text></svg>'

for chosen in LANGUAGES:
 for active in (True,False):
  name='active' if active else 'idle'
  (ASSETS/f'language-{chosen}-{name}.svg').write_text(language_button('Türkçe' if chosen=='tr' else 'English',active))

for lang in LANGUAGES:
 tr=lang=='tr'
 out=['<p align="right">']
 for chosen in LANGUAGES:
  target=URL if chosen=='tr' else URL+'/blob/main/README.en.md'
  state='active' if lang==chosen else 'idle'
  out.append(f'<a href="{target}"><img src="assets/language-{chosen}-{state}.svg" width="90" height="28" alt="{"Türkçe" if chosen=="tr" else "English"}"></a>')
 out+=['</p>','', '# Berfin Hazar','']
 lines=['Merhaba, ben Berfin.','Yapay zekâ ve makine öğrenmesi.','Görüntü işleme ve diffusion modelleri.','Öğreniyorum. Deniyorum. Geliştiriyorum.'] if tr else ["Hi, I’m Berfin.",'AI and machine learning.','Computer vision and diffusion models.','Learning. Experimenting. Building.']
 typing='https://readme-typing-svg.demolab.com?'+urlencode(dict(font='Fira Code',weight=400,size=19,duration=3000,pause=1300,color='777777',vCenter='true',width=650,height=38,lines=';'.join(lines)))
 out.append(f'<img src="{escape(typing,quote=True)}" width="650" alt="{escape(" · ".join(lines))}">')
 intro='Balıkesir Üniversitesi Bilgisayar Mühendisliği 4. sınıf öğrencisiyim. **Derin öğrenme, görüntü işleme ve diffusion modelleri** üzerine çalışıyor; öğrendiklerimi projelerle uyguluyorum.' if tr else 'Final-year Computer Engineering student at Balıkesir University. I work with **deep learning, computer vision and diffusion models**, putting what I learn into practice through projects.'
 out+=['',intro,'',f'[LinkedIn]({LINKEDIN}) · [{"E-posta" if tr else "Email"}](mailto:{EMAIL}) · [{"Tüm projeler" if tr else "All projects"}]({URL}?tab=repositories)','', '## '+('Projeler' if tr else 'Projects'),'']
 out+=['| '+('Proje | Odak |' if tr else 'Project | Focus |'),'| :--- | :--- |']
 descriptions_tr=['Uydu görüntülerinde diffusion tabanlı bulut ve gölge sentezi.','LangGraph ile README tutarlılığı kontrolü ve düzeltme iş akışı.','OCR, BERTurk ve Bi-LSTM ile Türkçe tez sınıflandırma.','n8n ile yapay zekâ haberleri ve iş ilanları için günlük bülten.','Kat planı ve telefon sensörleriyle kapalı alan navigasyonu.','Django REST ve React ile geliştirilen staj projesi.']
 descriptions_en=['Diffusion-based cloud and shadow synthesis for satellite imagery.','LangGraph workflows for checking and improving README consistency.','Turkish thesis classification with OCR, BERTurk and Bi-LSTM.','A daily AI news and job listings newsletter built with n8n.','Indoor navigation with floor plans and phone sensors.','An internship project built with Django REST and React.']
 for i,(repo,name,*_) in enumerate(PROJECTS):
  if not tr and repo=='Classification-Project': name='Academic Text Classification'
  if not tr and repo=='indoor-navigation-system': name='Indoor Navigation System'
  out.append(f'| [{name}]({URL}/{repo}) | {(descriptions_tr if tr else descriptions_en)[i]} |')
 out+=['','<details>',f'<summary>{"Diğer çalışmalar" if tr else "More experiments"}</summary>','']
 out += [f'- [{tr_name if tr else en_name}]({URL}/{repo})' for repo,tr_name,en_name in MORE]
 out+=['','</details>','','## '+('Teknolojiler' if tr else 'Toolkit'),'','`Python` `PyTorch` `scikit-learn` `OpenCV` `NumPy` `Pandas`','', '`LangGraph` `n8n` `Ollama` · `Django` `React` `TypeScript` · `Docker` `Git`','', '## '+('GitHub aktivitem' if tr else 'GitHub activity'),'']
 out.append(f'<picture>\n<source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/activity-{lang}-dark.svg">\n<img src="profile-3d-contrib/activity-{lang}-light.svg" width="100%" alt="{"Son bir yıllık gerçek GitHub katkılarımın 3D görünümü" if tr else "My actual GitHub contributions over the past year in 3D"}">\n</picture>')
 out+=['', '<sub>'+('Gerçek katkı verilerimle her gün otomatik güncellenir.' if tr else 'Updated automatically every day from my actual contributions.')+' · [GitHub Profile 3D Contrib](https://github.com/yoshi389111/github-profile-3d-contrib)</sub>','']
 (ROOT/('README.md' if tr else 'README.en.md')).write_text('\n'.join(out))

settings=[]
for lang in LANGUAGES:
 for theme in ('dark','light'):
  dark=theme=='dark'
  settings.append(dict(type='normal',fileName=f'activity-{lang}-{theme}.svg',backgroundColor='#0d1117' if dark else '#ffffff',foregroundColor='#c9d1d9' if dark else '#24292f',strongColor='#c9d1d9' if dark else '#24292f',weakColor='#8b949e' if dark else '#6e7781',radarColor='#8899aa',growingAnimation=False,contribColors=['#20252b','#35424f','#596c7e','#8c9fb3','#d0d9e2'] if dark else ['#e9ecef','#cbd5e1','#94a3b8','#64748b','#334155'],l10n=dict(commit='Gönderim',repo='Depo',review='İnceleme',pullreq='PR',issue='Konu',contrib='katkı') if lang=='tr' else dict(commit='Commit',repo='Repo',review='Review',pullreq='PullReq',issue='Issue',contrib='contributions')))
(ROOT/'.github/profile-3d-settings.json').write_text(json.dumps(settings,ensure_ascii=False,indent=2)+'\n')
