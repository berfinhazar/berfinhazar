"""Generate both profile languages. Run with Python 3; no dependencies."""
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'https://github.com/berfinhazar'
LINKEDIN = 'https://www.linkedin.com/in/berfin-hazar-8355502a6/'
EMAIL = 'berfinhazar05@gmail.com'

PROJECTS = [
    ('Cloud-Diffusion', 'Cloud Diffusion', 'Cloud Diffusion',
     'DiffusionSat tabanlı, güneş geometrisine göre fiziksel olarak tutarlı bulut ve gölge sentezini araştıran çalışma.',
     'A DiffusionSat-based project exploring physically consistent cloud and shadow synthesis conditioned on solar geometry.',
     'Python · PyTorch · DiffusionSat'),
    ('readme-loop', 'Readme Loop', 'Readme Loop',
     'README tutarsızlıklarını ve olası gizli bilgi sızıntılarını tespit eden, düzeltme önerilerini yeniden değerlendiren LangGraph iş akışı.',
     'A LangGraph workflow that detects README drift and potential secret exposure, proposes fixes and evaluates its revisions.',
     'Python · LangGraph'),
    ('Classification-Project', 'Akademik Metin Sınıflandırma', 'Academic Text Classification',
     'Yakın disiplinli Türkçe tezlerin OCR, BERTurk ve Bi-LSTM ile otomatik sınıflandırılması.',
     'Automatic classification of closely related Turkish academic theses with OCR, BERTurk and Bi-LSTM.',
     'OCR · BERTurk · Bi-LSTM'),
    ('ai-news-and-jobs-automation', 'AI News & Jobs Automation', 'AI News & Jobs Automation',
     'Yapay zekâ haberlerini ve AI/ML iş ilanlarını toplayan, analiz eden ve günlük e-posta bülteni hazırlayan n8n otomasyonu.',
     'An n8n workflow that collects AI news and AI/ML job listings, analyzes them and prepares a daily email newsletter.',
     'n8n · LLMs · Automation'),
    ('Spotify-Clone', 'Spotify Clone', 'Spotify Clone',
     'Django REST ve React ile kimlik doğrulama, arama, çalma listeleri, favoriler ve oynatıcı arayüzü içeren staj projesi.',
     'An internship project with Django REST and React: authentication, search, playlists, favorites and a player interface.',
     'Django REST · React · Docker'),
]
MORE = [
    ('CNN-ile-Gercek-Zamanli-Rakam-Tanima', 'Gerçek zamanlı rakam tanıma', 'Real-time digit recognition'),
    ('Poz-Analiz-Calismasi', 'MediaPipe ve OpenCV ile poz analizi', 'Pose analysis with MediaPipe and OpenCV'),
    ('Clustering-Project', 'Akademik metinlerde anlamsal kümeleme', 'Semantic clustering of academic texts'),
    ('data-ai-bootcamp', 'Hacker News üzerinde veri analizi ve NLP', 'Data analysis and NLP on Hacker News'),
    ('langgraph-calismalari', 'LangGraph ile ajan ve iş akışı çalışmaları', 'LangGraph agent and workflow experiments'),
    ('baun-staj-sistemi', 'Yapay zekâ destekli staj yönetim sistemi', 'AI-assisted internship management system'),
]
# Each logo badge is a link to its official project site.
TECHNOLOGIES = [
    ('Diller & Web', 'Languages & Web', [
        ('Python', 'python', '3776AB', 'https://www.python.org/'),
        ('TypeScript', 'typescript', '3178C6', 'https://www.typescriptlang.org/'),
        ('React', 'react', '20232A', 'https://react.dev/'),
        ('Django', 'django', '092E20', 'https://www.djangoproject.com/'),
    ]),
    ('Makine Öğrenmesi & Veri', 'Machine Learning & Data', [
        ('PyTorch', 'pytorch', 'EE4C2C', 'https://pytorch.org/'),
        ('scikit-learn', 'scikitlearn', 'F7931E', 'https://scikit-learn.org/stable/'),
        ('OpenCV', 'opencv', '5C3EE8', 'https://opencv.org/'),
        ('NumPy', 'numpy', '013243', 'https://numpy.org/'),
        ('Pandas', 'pandas', '150458', 'https://pandas.pydata.org/'),
    ]),
    ('Ajanlar & Otomasyon', 'Agents & Automation', [
        ('LangGraph', 'langgraph', '1C3C3C', 'https://docs.langchain.com/oss/python/langgraph/overview'),
        ('n8n', 'n8n', 'EA4B71', 'https://n8n.io/'),
        ('Ollama', 'ollama', '171717', 'https://ollama.com/'),
    ]),
    ('Araçlar', 'Tools', [
        ('Docker', 'docker', '2496ED', 'https://www.docker.com/'),
        ('Git', 'git', 'F05032', 'https://git-scm.com/'),
        ('Jupyter', 'jupyter', 'F37626', 'https://jupyter.org/'),
        ('Google Colab', 'googlecolab', 'F9AB00', 'https://colab.research.google.com/'),
    ]),
]

def badge(label, logo, color, target, style='for-the-badge'):
    name = quote(label.replace('-', '--').replace('_', '__'), safe='')
    src = 'https://img.shields.io/badge/' + name + '-' + color + '?' + urlencode({
        'style': style, 'logo': logo, 'logoColor': 'white',
    })
    return f'<a href="{escape(target, quote=True)}"><img src="{escape(src, quote=True)}" alt="{escape(label)}"></a>'

for lang in ('tr', 'en'):
    tr = lang == 'tr'
    out = ['<p align="right">']
    for chosen in ('tr', 'en'):
        target = PROFILE if chosen == 'tr' else PROFILE + '/blob/main/README.en.md'
        state = 'active' if chosen == lang else 'idle'
        label = 'Türkçe' if chosen == 'tr' else 'English'
        out.append(f'<a href="{target}"><img src="assets/language-{chosen}-{state}.svg" width="90" height="28" alt="{label}"></a>')
    greeting = 'Merhaba, ben Berfin 👋' if tr else "Hi, I'm Berfin 👋"
    out += ['</p>', '', f'<h1 align="center">{greeting}</h1>', '', '<p align="center">']
    lines = [
        'Yapay zekâ ve makine öğrenmesi', 'Görüntü işleme ve diffusion modelleri',
        'Öğreniyorum. Deniyorum. Geliştiriyorum.',
    ] if tr else [
        'Artificial intelligence and machine learning', 'Computer vision and diffusion models',
        'Learning. Experimenting. Building.',
    ]
    typing = 'https://readme-typing-svg.demolab.com?' + urlencode({
        'font': 'Fira Code', 'weight': 400, 'size': 19, 'duration': 3000,
        'pause': 1300, 'color': '6F8EAA', 'center': 'true', 'vCenter': 'true',
        'width': 680, 'height': 42, 'lines': ';'.join(lines),
    })
    out += [f'<img src="{escape(typing, quote=True)}" width="680" alt="{escape(" · ".join(lines))}">', '</p>', '', '<p align="center">']
    out += [badge('LinkedIn', 'linkedin', '0A66C2', LINKEDIN, 'flat-square'),
            badge('E-posta' if tr else 'Email', 'gmail', 'D14836', 'mailto:' + EMAIL, 'flat-square'), '</p>', '']
    if tr:
        out += [
            '## Hakkımda', '',
            '**Balıkesir Üniversitesi Bilgisayar Mühendisliği 4. sınıf öğrencisiyim.** Yapay zekâ ve makine öğrenmesiyle ilgileniyor, öğrendiklerimi farklı problemlere yönelik projelerle uyguluyorum.', '',
            'Özellikle **derin öğrenme, görüntü işleme ve diffusion modelleri** üzerine çalışıyorum. Son dönemde uydu görüntülerinde fiziksel olarak tutarlı bulut ve gölge sentezine odaklanıyorum. Akademik metinlerin sınıflandırılması, gerçek zamanlı görüntü analizi ve yapay zekâ destekli otomasyon da üzerinde çalıştığım alanlar arasında.', '',
            '- **Geliştirme:** Python ve PyTorch başta olmak üzere farklı dil ve araçlarla deneyler yapıyor; öğrendiklerimi çalışan uygulamalara dönüştürüyorum.',
            '- **Keşfettiklerim:** LangGraph ile yapay zekâ ajanları, RAG uygulamaları ve n8n ile otomasyon iş akışları geliştiriyorum.',
            '- **Deneyim:** Akademik çalışmalarımı stajlar ve uygulamalı projelerle destekleyerek gerçek dünya deneyimi kazanmaya çalışıyorum.', '',
            'Fikir alışverişi yapmak veya iletişime geçmek istersen [LinkedIn üzerinden](https://www.linkedin.com/in/berfin-hazar-8355502a6/) ya da [e-posta ile](mailto:berfinhazar05@gmail.com) ulaşabilirsin.', '',
        ]
    else:
        out += [
            '## About me', '',
            "I'm a final-year **Computer Engineering student at Balıkesir University**. I explore artificial intelligence and machine learning, applying what I learn to projects that address different kinds of problems.", '',
            'My main interests are **deep learning, computer vision and diffusion models**. Recently, I have focused on physically consistent cloud and shadow synthesis for satellite imagery. My work also includes academic text classification, real-time visual analysis and AI-assisted automation.', '',
            '- **Building:** I experiment with Python, PyTorch and other languages and tools, turning what I learn into working applications.',
            '- **Exploring:** I develop AI agent workflows with LangGraph, experiment with RAG applications and build automations with n8n.',
            '- **Experience:** I complement my academic work with internships and practical projects to gain real-world experience.', '',
            f'For a conversation or to exchange ideas, connect on [LinkedIn]({LINKEDIN}) or send me an [email](mailto:{EMAIL}).', '',
        ]
    out += ['## ' + ('Seçilmiş projeler' if tr else 'Selected projects'), '', '<table>']
    for i, (repo, name_tr, name_en, desc_tr, desc_en, stack) in enumerate(PROJECTS):
        if i % 2 == 0:
            out.append('<tr>')
        span = ' colspan="2"' if i == len(PROJECTS) - 1 and len(PROJECTS) % 2 else ''
        out += [f'<td width="50%" valign="top"{span}>', '',
                f'### [{name_tr if tr else name_en} ↗]({PROFILE}/{repo})', '',
                desc_tr if tr else desc_en, '', f'<sub>{stack}</sub>', '', '</td>']
        if i % 2 or i == len(PROJECTS) - 1:
            out.append('</tr>')
    out += ['</table>', '', '<details>', f'<summary>{"Diğer çalışmalar" if tr else "More experiments"}</summary>', '']
    out += [f'- [{name_tr if tr else name_en}]({PROFILE}/{repo})' for repo, name_tr, name_en in MORE]
    out += ['', '</details>', '', '## ' + ('Diller & Teknolojiler' if tr else 'Languages & Technologies'), '']
    for title_tr, title_en, technologies in TECHNOLOGIES:
        out += ['**' + (title_tr if tr else title_en) + '**', '']
        out += [badge(*technology) for technology in technologies]
        out.append('')
    out += ['## ' + ('GitHub aktivitem' if tr else 'GitHub activity'), '', '<picture>',
            f'<source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/activity-{lang}-dark.svg">',
            f'<img src="profile-3d-contrib/activity-{lang}-light.svg" width="100%" alt="{"Son bir yıllık gerçek GitHub katkılarımın 3D görünümü" if tr else "My actual GitHub contributions over the past year in 3D"}">',
            '</picture>', '', '<sub>' + ('Gerçek katkı verilerimle her gün otomatik güncellenir.' if tr else 'Updated automatically every day from my actual contributions.') + ' · [GitHub Profile 3D Contrib](https://github.com/yoshi389111/github-profile-3d-contrib)</sub>', '']
    (ROOT / ('README.md' if tr else 'README.en.md')).write_text('\n'.join(out))
