"""Generate the three static profiles, citation files, redirects and sitemap."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://mark-sun-hub.github.io/'
SCHOLAR = 'https://scholar.google.com/citations?user=g2DUvToAAAAJ'
LINKEDIN = 'https://www.linkedin.com/in/%E5%BA%B7%E5%93%B2-%E5%AD%99-1468a5318/'
GITHUB = 'https://github.com/Mark-Sun-Hub'
ORCID = 'https://orcid.org/0009-0005-8676-5323'
COAUTHORS = {'Wenchao Yue':'KheeXAMAAAAJ', 'Hongliang Ren':'rcF7N44AAAAJ'}
EMAILS = ['1155252172@link.cuhk.edu.hk', 'kangzhe.sun.22@alumni.ucl.ac.uk']
LANGS = [('en', '', 'EN'), ('zh-Hans', 'zh-cn/', '简'), ('zh-Hant', 'zh-hk/', '繁')]

papers = [
    dict(key='pem', image='pem.png', size=(500,427), cite='Sun2026PEM', venue='SmartBot', year='2026',
         title='Piezo-Electro-Magnetic Interface With Tunable Stiffness for Bidirectional Haptic Interaction',
         authors=['Kangzhe Sun', 'Wenchao Yue', 'Yongzun Yang', 'Hongliang Ren'],
         doi='10.1002/smb2.70082', url='https://onlinelibrary.wiley.com/doi/full/10.1002/smb2.70082',
         fields={'journal':'SmartBot', 'eid':'e70082'}, equal=2,
         summary=['Our probe maps differences in tissue stiffness and turns that map into forces the operator can feel during robotic palpation.',
                  '探头绘制组织的相对刚度分布图，再将刚度差异转化为操作者能感受到的力反馈，用于机器人触诊。',
                  '探頭繪製組織的相對剛度分佈圖，再將剛度差異轉化為操作者能感受到的力回饋，用於機械人觸診。'],
         alt=['PEM interface for stiffness sensing, mapping and haptic rendering', '压电电磁界面的刚度感知、映射与触觉反馈', '壓電電磁介面的剛度感知、映射與觸覺回饋']),
    dict(key='needle', image='needle.gif', size=(550,488), cite='Yue2026Needle', venue='IEEE/RSJ IROS', year='2026',
         title='Bio-inspired Self-Oscillating Needle Transducer with Unified In-Keyhole Sensing and Actuation Capability',
         authors=['Wenchao Yue', 'Ruiyang Zhang', 'Kangzhe Sun', 'Hiu Ching Cheung', 'Ruizhou Zhao',
                  'Yixin Zhang', 'Chao Xu', 'Wu Yuan', 'Hongliang Ren'],
         doi='10.1109/IROS61738.2026.11777041', url='https://ieeexplore.ieee.org/abstract/document/11777041/',
         fields={'booktitle':'2026 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)',
                 'pages':'10136--10143'}, equal=3,
         summary=['A single piezoelectric element vibrates the needle and senses contact force. Changes in resonance also reveal how far the needle has entered a fluid.',
                  '同一个压电元件既驱动针尖振动，也感知接触力。通过共振频率的变化，还能估计针在液体中的插入深度。',
                  '同一個壓電元件既驅動針尖振動，也感知接觸力。透過共振頻率的變化，還能估計針在液體中的插入深度。'],
         alt=['Wasp-inspired needle transducer and experimental prototype', '仿寄生蜂针式换能器与实验原型', '仿寄生蜂針式換能器與實驗原型'])
]

def save(path, text):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text.strip() + '\n', encoding='utf-8')

def citation(p):
    kind = 'article' if 'journal' in p['fields'] else 'inproceedings'
    authors = ' and '.join(', '.join(reversed(a.rsplit(' ', 1))) for a in p['authors'])
    fields = dict(author=authors, title='{'+p['title']+'}', **p['fields'], year=p['year'], doi=p['doi'], url=p['url'])
    bib = '@'+kind+'{'+p['cite']+',\n' + ',\n'.join('  '+k+' = {'+v+'}' for k,v in fields.items())+'\n}'
    save('citations/'+p['key']+'.bib', bib)
    return bib

def icon(key):
    paths = {
        'out': 'M5 15 15 5M5 5h10v10',
        'up': 'M10 17V3M4 9l6-6 6 6',
        'down': 'M10 2v11m-5-5 5 5 5-5M3 16v2h14v-2',
        'expand': 'M12 3h5v5M8 17H3v-5M3 17l5-5m4-4 5-5',
        'quote': 'M8 4Q3 6 3 12v3h5v-5H3M17 4q-5 2-5 8v3h5v-5h-5',
        'pause': 'M7 4v12M13 4v12',
        'play': 'M5 3l11 7-11 7Z',
        'moon': 'M17.7 12.2A8 8 0 0 1 7.8 2.3a8 8 0 1 0 9.9 9.9Z',
        'sun': 'M14 10a4 4 0 1 1-8 0 4 4 0 1 1 8 0ZM10 1v2m0 14v2M1 10h2m14 0h2M3.6 3.6 5 5m10 10 1.4 1.4M3.6 16.4 5 15M15 5l1.4-1.4',
        'close': 'm4 4 12 12M4 16 16 4',
        'mail': 'M2 4h16v12H2zM2 5l8 6 8-6',
        'copy': 'M7 7h10v10H7zM4 13H3V3h10v1',
    }
    return f'<svg class="icon {key}" viewBox="0 0 20 20" aria-hidden="true"><path d="{paths[key]}"/></svg>'

def article(p, i):
    names = []
    for j, name in enumerate(p['authors']):
        label = f'<strong>{name}</strong>' if name == 'Kangzhe Sun' else name
        if name in COAUTHORS:
            label = f'<a href="https://scholar.google.com/citations?user={COAUTHORS[name]}">{name}</a>'
        names.append(f'<span class="author">{label}</span>' + ('<sup>†</sup>' if j < p['equal'] else ''))
    note = ['Equal contribution','共同贡献','共同貢獻'][i]
    equal = f'<span class="equal">† {note}</span>' if p['equal'] else ''
    if p['key']=='pem':
        equal = '<span class="equal">† '+['Joint first authors','共同第一作者','共同第一作者'][i]+'</span>'
    credit = ('<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>' if p['key']=='pem' else '© 2026 IEEE')
    # Small decorative pen strokes separate the figure number from the rights line.
    flourish = {
        'pem': 'M0 6C8 6 9 1 16 1S24 6 32 6M0 6C8 6 9 11 16 11S24 6 32 6M5 6Q16 1 27 6Q16 11 5 6',
        'needle': 'M0 6C7 6 7 1 12 1S17 11 22 11S26 6 32 6M0 6C7 6 7 11 12 11S17 1 22 1S26 6 32 6',
    }[p['key']]
    read = ['Paper','论文原文','論文原文'][i]
    enlarge = ['Enlarge figure', '放大原图', '放大原圖'][i]
    cite = ['Cite', '引用', '引用'][i]
    bib = (ROOT / 'citations' / (p['key']+'.bib')).read_text().strip()
    return f"""
    <article lang="{LANGS[i][0]}">
      <figure class="figure"><a class="zoom" aria-label="{enlarge} · {p['venue']}" href="/img/{p['image']}" target="_blank" rel="noopener"><img width="{p['size'][0]}" height="{p['size'][1]}" src="/img/{p['image']}" alt="{p['alt'][i]}"><span aria-hidden="true">{icon('expand')}</span></a><figcaption>
        <i>Fig. 1</i>
        <span class="penline" aria-hidden="true"><svg width="32" height="12" viewBox="0 0 32 12"><path d="{flourish}"/></svg></span>
        <span class="rights">{credit}</span>
      </figcaption></figure>
      <div>
        <div class="venue">{p['venue']} <span>{p['year']}</span></div>
        <h3 lang="en"><a href="{p['url']}">{p['title']}</a></h3>
        <div class="authors" lang="en">{', '.join(names)} {equal}</div>
        <p>{p['summary'][i]}</p>
        <div class="actions">
          <span><a href="{p['url']}">{read}{icon('out')}</a></span>
          <span><a href="https://doi.org/{p['doi']}">DOI{icon('out')}</a></span>
          <button type="button" class="cite" hidden>{icon('quote')}{cite}</button>
          <a download href="/citations/{p['key']}.bib">BibTeX{icon('down')}</a>
        </div>
        <template class="citation">{escape(bib)}</template>
      </div>
    </article>"""

def page(i):
    lang, path, _ = LANGS[i]
    def t(en, cn, hk):
        return (en,cn,hk)[i]
    cnname = t('孙康哲','孙康哲','孫康哲')
    name, other = ('Kangzhe Sun',cnname) if i == 0 else (cnname, 'Kangzhe Sun')
    display = '<span>Kangzhe</span> <em>Sun</em>' if i == 0 else name
    secondary = other if i == 0 else 'Kangzhe <em>Sun</em>'
    pause = t('Pause background animation','暂停背景动画','暫停背景動畫')
    play = t('Play background animation','播放背景动画','播放背景動畫')
    theme = t('Dark mode','深色模式','深色模式')
    close = t('Close','关闭','關閉')
    copy = t('Copy BibTeX','复制 BibTeX','複製 BibTeX')
    copied = t('Copied','已复制','已複製')
    manual = t('Select and copy the citation below','请手动复制下方引用','請手動複製下方引用')
    about = t('About','简介','簡介')
    pubs = t('Publications','学术论文','學術論文')
    edu = t('Education','教育经历','教育經歷')
    cuhk = t('The Chinese University of Hong Kong','香港中文大学','香港中文大學')
    ucl = t('University College London','伦敦大学学院','倫敦大學學院')
    phd = t('PhD in Electronic Engineering (in progress)','电子工程博士在读','電子工程博士在讀')
    beng = t('BEng in Electronic and Electrical Engineering','电子与电气工程学士','電子與電氣工程學士')
    intro = t('I’m a PhD student in Electronic Engineering at <a href="https://www.cuhk.edu.hk/">The Chinese University of Hong&nbsp;Kong</a>. I received my BEng from <a href="https://www.ucl.ac.uk/">University College London</a>.',
              '我在<a href="https://www.cuhk.edu.hk/">香港中文大学</a>电子工程系攻读博士学位，本科毕业于<a href="https://www.ucl.ac.uk/">伦敦大学学院</a>电子与电气工程专业。',
              '我在<a href="https://www.cuhk.edu.hk/">香港中文大學</a>電子工程學系攻讀博士學位，本科畢業於<a href="https://www.ucl.ac.uk/">倫敦大學學院</a>電子與電氣工程專業。')
    research = t('My research spans <strong>embodied AI</strong> and <strong>medical robotics</strong>. I study how robots use touch to guide their movements. I also build haptic interfaces that let people feel differences in tissue stiffness through a robotic probe.',
                 '我研究<strong>具身智能</strong>与<strong>医疗机器人</strong>，关注机器人如何根据触觉调整动作。我也开发触觉传感器和力反馈装置，让操作者通过机器人探头感受组织的软硬差异。',
                 '我研究<strong>具身智能</strong>與<strong>醫療機械人</strong>，關注機械人如何根據觸覺調整動作。我也開發觸覺感測器和力回饋裝置，讓操作者透過機械人探頭感受組織的軟硬差異。')
    desc = t('Kangzhe Sun (孙康哲) is a PhD student in Electronic Engineering at The Chinese University of Hong Kong. His research spans embodied AI, medical robotics, tactile sensing and haptics.',
             '孙康哲（Kangzhe Sun），香港中文大学电子工程系博士在读，研究具身智能、医疗机器人、触觉感知与力反馈。个人简介、学术论文及联系方式。',
             '孫康哲（Kangzhe Sun），香港中文大學電子工程學系博士在讀，研究具身智能、醫療機械人、觸覺感知與力回饋。個人簡介、學術論文及聯絡方式。')
    title = t('Kangzhe Sun | Embodied AI and Medical Robotics at CUHK','孙康哲 Kangzhe Sun | 香港中文大学具身智能与医疗机器人研究','孫康哲 Kangzhe Sun | 香港中文大學具身智能與醫療機械人研究')
    person = {'@type':'Person','@id':BASE+'#kangzhe-sun','name':'Kangzhe Sun',
              'alternateName':['孙康哲','孫康哲'],'url':BASE,'image':BASE+'img/kangzhe-sun.jpg',
              'affiliation':{'@type':'CollegeOrUniversity','name':'The Chinese University of Hong Kong'},
              'alumniOf':{'@type':'CollegeOrUniversity','name':'University College London'},
              'sameAs':[SCHOLAR,ORCID,GITHUB,LINKEDIN], 'jobTitle':'PhD Student in Electronic Engineering',
              'knowsAbout':['Embodied AI','Medical Robotics','Tactile Sensing','Haptic Interfaces','Piezoelectric Transducers']}
    data = {'@context':'https://schema.org','@type':'ProfilePage','url':BASE+path, 'mainEntity':person,
            'hasPart':[{'@type':'ScholarlyArticle','name':p['title'],'url':p['url'],'identifier':p['doi'],
                        'author':[{'@id':person['@id']} if n==person['name'] else {'@type':'Person','name':n} for n in p['authors']]} for p in papers]}
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{slug}">' for l,slug,_ in LANGS)
    languages = ' '.join(f'<a href="/{slug}" lang="{l}" hreflang="{l}" aria-label="{label}"'+(' aria-current="page"' if l==lang else '')+'>'+short+'</a>' for (l,slug,short),label in zip(LANGS,['English','简体中文','繁體中文']))
    emails = ''.join(f'<a href="mailto:{addr}">{addr}</a>' for addr in EMAILS)
    save(path+'index.html',f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="max-image-preview:large">
<link rel="canonical" href="{BASE}{path}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}img/kangzhe-sun.jpg">
<meta property="og:image:alt" content="Kangzhe Sun">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="color-scheme" content="light dark">
<link rel="preload" href="/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<script>try {{ const theme=localStorage.getItem('ks-theme'); if(theme==='dark'||theme==='light') document.documentElement.dataset.theme=theme }} catch {{}}</script>
<link rel="stylesheet" href="/style.css?v=paper1">
<script src="/profile.js?v=paper1" defer></script>
<script src="/tide.js?v=margin2" defer></script>
<script type="application/ld+json">{json.dumps(data, ensure_ascii=False,indent=2)}</script>
</head>
<body id="about">
<div id="tide" aria-hidden="true">
  <svg viewBox="0 0 100 320" preserveAspectRatio="none" focusable="false">
    <g class="contours"></g>
  </svg>
</div>
<header>
  <a class="monogram" href="#about" aria-label="Kangzhe Sun">K<em>S</em><span>.</span></a>
  <nav><a href="#about">{about}</a><a href="#publications">{pubs}</a><a href="#education">{edu}</a></nav>
  <div class="languages">{languages}</div>
  <div class="settings">
    <button id="motion" aria-label="{pause}" title="{pause}" data-pause="{pause}" data-play="{play}" hidden>{icon('pause')}{icon('play')}</button>
    <button id="theme" aria-label="{theme}" title="{theme}" aria-pressed="false" hidden>{icon('moon')}{icon('sun')}</button>
  </div>
</header>
<main>
  <section class="intro" aria-labelledby="profile">
    <h1 id="profile"><span class="name">{display}</span> <span class="other">{secondary}</span></h1>
    <div class="portrait">
      <canvas aria-hidden="true" width="480" height="480"></canvas>
      <img src="/img/kangzhe-sun.jpg" width="460" height="460" alt="Kangzhe Sun" fetchpriority="high">
    </div>
    <div class="bio"><p>{intro}</p><p>{research}</p></div>
    <div class="contact">
      <div class="profiles"><a href="{SCHOLAR}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 9 12 2l11 7-11 7zM5 13v5q7 6 14 0v-5l-7 5zM21 12v8h1v-9z"/></svg>Google Scholar</a>
      <a href="{ORCID}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path fill="white" d="M6 9h2v9H6zm4 0h4a4.5 4.5 0 0 1 0 9h-4zm2 1.6v5.8h2a2.9 2.9 0 0 0 0-5.8Z" fill-rule="evenodd"/><circle cx="7" cy="6.6" r="1.1" fill="white"/></svg>ORCID</a>
      <a href="{GITHUB}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1a11 11 0 0 0-3.5 21.4c.6.1.8-.2.8-.5v-2.1c-3.2.7-3.9-1.3-3.9-1.3-.5-1.4-1.3-1.8-1.3-1.8-1.1-.8.1-.8.1-.8 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.7.4-1.2.7-1.5-2.6-.3-5.3-1.3-5.3-5.6 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0C17.3 4.5 18.3 4.8 18.3 4.8c.6 1.6.2 2.8.1 3.1.7.8 1.2 1.8 1.2 3.1 0 4.3-2.7 5.3-5.3 5.6.5.4.8 1.1.8 2.2v3c0 .3.2.6.8.5A11 11 0 0 0 12 1Z"/></svg>GitHub</a>
      <a href="{LINKEDIN}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="3"/><circle cx="6.6" cy="6.4" r="1.8" fill="white"/><path d="M5 9.5h3.2V19H5zm5.3 0h3.1v1.3a3.6 3.6 0 0 1 3.1-1.6c3 0 3.7 1.8 3.7 4.6V19H17v-4.7c0-1.2-.1-2.4-1.6-2.4s-1.9 1.2-1.9 2.4V19h-3.2Z" fill="white"/></svg>LinkedIn</a></div>
      <div class="emails">{icon('mail')}{emails}</div>
    </div>
  </section>
  <section id="publications">
    <div class="section-head"><h2>{pubs}</h2><a href="/citations/kangzhe-sun.bib" download>{t('All BibTeX','全部 BibTeX','全部 BibTeX')}{icon('down')}</a></div>
{''.join(article(p,i) for p in papers)}
  </section>
  <section id="education">
    <div class="section-head"><h2>{edu}</h2></div>
    <div class="degree"><div><h3>{cuhk}</h3>{phd}</div><span>{t('Sep 2025 – Present','2025 年 9 月至今','2025 年 9 月至今')}</span></div>
    <div class="degree"><div><h3>{ucl}</h3>{beng}</div><span>{t('Sep 2022 – Aug 2025','2022 年 9 月 – 2025 年 8 月','2022 年 9 月 – 2025 年 8 月')}</span></div>
  </section>
</main>
<footer>© 2026 Kangzhe Sun <a href="#about">{t('Back to top','回到顶部','回到頂部')}{icon('up')}</a></footer>
<dialog id="viewer" aria-labelledby="viewer-title">
  <div class="dialog-head"><h3 id="viewer-title"></h3><button class="close" aria-label="{close}">{icon('close')}</button></div>
  <img class="full-image" alt="" hidden>
  <div class="image-credit" hidden></div>
  <div class="bib" hidden><pre tabindex="0"></pre>
    <div class="bib-foot"><button class="copy" data-done="{copied}" data-manual="{manual}">{icon('copy')}{copy}</button><span role="status"></span></div>
  </div>
</dialog>
</body>
</html>""")

if __name__ == '__main__':
    save('citations/kangzhe-sun.bib', '\n\n'.join(citation(p) for p in papers))
    for i in range(len(LANGS)):
        page(i)
    for old in ['about', 'about-myself', 'p/about-myself', 'en', 'contact', 'categories/profile', 'archives', 'post']:
        target = '/#publications' if old in ('archives','post') else '/'
        save(old+'/index.html', f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Kangzhe Sun</title><link rel="canonical" href="{BASE}"><meta http-equiv="refresh" content="0;url={target}"><a href="{target}">Kangzhe Sun</a></html>')
    urls = '\n'.join(f'  <url><loc>{BASE}{slug}</loc></url>' for _,slug,_ in LANGS)
    save('sitemap.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>')
    save('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml')
