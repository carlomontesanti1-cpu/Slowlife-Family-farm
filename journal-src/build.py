#!/usr/bin/env python3
"""Builds the Journal (journal/) from journal-src/articles/*.json. Run from the repo root: python3 journal-src/build.py"""
import json, glob, re, html, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.slowlifefamilyfarm.com'
src = open(os.path.join(ROOT, 'terms.html'), encoding='utf8').read()
def absolutize(s):
    s = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]+)"', r'\1="/\2"', s)
    return s.replace('href="/index.html"', 'href="/"').replace('https://blog.slowlifefamilyfarm.com/', '/journal/')
header = absolutize(src[src.index('<a class="skip"'):src.index('<main')])
footer = absolutize(src[src.index('</main>') + 7:])
footer = re.sub(r'site\.js\?v=\d+', 'site.js?v=260', footer)
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} | Slowlife Family Farm</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Slowlife Family Farm">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#2a4d4c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v=283">
<link rel="stylesheet" href="/journal/journal.css?v={cssv}">
<script>try{{if(localStorage.getItem('sl-consent')!=='yes')document.documentElement.className+=' no-consent'}}catch(e){{document.documentElement.className+=' no-consent'}}</script>
{schema}
</head>
<body>
'''
CSSV = '6'
def esc(s): return html.escape(s, quote=True)
def nice(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
PHOTOS = json.load(open(os.path.join(ROOT, 'journal-src/photos.json'), encoding='utf8'))
CREDITS = json.load(open(os.path.join(ROOT, 'journal-src/credits.json'), encoding='utf8'))
LICENSES = {'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/', 'CC BY-SA 3.0': 'https://creativecommons.org/licenses/by-sa/3.0/', 'CC BY-SA 2.0': 'https://creativecommons.org/licenses/by-sa/2.0/', 'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/', 'CC BY 3.0': 'https://creativecommons.org/licenses/by/3.0/', 'CC BY 2.0': 'https://creativecommons.org/licenses/by/2.0/', 'CC BY 2.5': 'https://creativecommons.org/licenses/by/2.5/', 'CC0': 'https://creativecommons.org/publicdomain/zero/1.0/'}
def figure(key):
    ph = PHOTOS[key]; credit = ''
    if key in CREDITS:
        c = CREDITS[key]; lic = c['license']
        lic_html = f'<a href="{LICENSES[lic]}" rel="nofollow noopener" target="_blank">{esc(lic)}</a>' if lic in LICENSES else esc(lic)
        credit = f' <span class="jr-credit">Photo: <a href="{c["page"]}" rel="nofollow noopener" target="_blank">{esc(c["artist"])}, Wikimedia Commons</a>, {lic_html}.</span>'
    return f'<figure><img src="/journal/img/{key}.jpg" alt="{esc(ph["alt"])}" loading="lazy" width="1600" height="1067"><figcaption>{esc(ph["caption"])}{credit}</figcaption></figure>'
def hero_credit(a):
    key = a['image'].rsplit('.', 1)[0]
    if key not in CREDITS: return ''
    c = CREDITS[key]; lic = c['license']
    lic_html = f'<a href="{LICENSES[lic]}" rel="nofollow noopener" target="_blank">{esc(lic)}</a>' if lic in LICENSES else esc(lic)
    return f'\n<p class="jr-credit jr-hero-credit">Photo: <a href="{c["page"]}" rel="nofollow noopener" target="_blank">{esc(c["artist"])}, Wikimedia Commons</a>, {lic_html}.</p>'
def with_photos(a):
    body = a['body']; missing = []
    def rep(m):
        key = a.get('section_photos', {}).get(html.unescape(m.group(1)))
        if not key: missing.append(m.group(1)); return m.group(0)
        return m.group(0) + '\n' + figure(key)
    body = re.sub(r'<h2>(.*?)</h2>', rep, body)
    if missing: print('NO PHOTO under:', a['slug'], missing)
    return body
arts = sorted((json.load(open(f, encoding='utf8')) for f in glob.glob(os.path.join(ROOT, 'journal-src/articles/*.json'))), key=lambda a: a['date'], reverse=True)
for a in arts:
    url = f"{SITE}/journal/{a['slug']}/"
    img = f"{SITE}/journal/img/{a['image']}"
    faq = ''.join(f"<details>\n<summary>{esc(q)}</summary>\n<p>{ans}</p>\n</details>\n" for q, ans in a['faq'])
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "image": img, "datePublished": a['date'], "dateModified": a.get('updated', a['date']), "inLanguage": "en", "mainEntityOfPage": url, "author": [{"@type": "Person", "name": "Carlo Montesanti", "url": SITE + "/our-story.html#carlo"}, {"@type": "Person", "name": "Jessie Ellen Jowers", "url": SITE + "/our-story.html#jessie"}], "publisher": {"@type": "Organization", "name": "Slowlife Family Farm", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png"}}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Journal", "item": SITE + "/journal/"}, {"@type": "ListItem", "position": 3, "name": a['title'], "item": url}]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ans)}} for q, ans in a['faq']]}]
    page = HEAD.format(title=esc(a.get('seo_title', a['title'])), desc=esc(a['desc']), url=url, image=img, ogtype='article', cssv=CSSV, schema='<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>')
    page += header + f'''<main id="main" class="jr">
<article>
<header class="jr-head">
<div class="eyebrow"><a href="/journal/">Journal</a> · {esc(a['topic'])}</div>
<h1>{esc(a['title'])}</h1>
<p class="jr-by">By Carlo and Jessie · {nice(a['date'])}</p>
</header>
<img class="jr-hero" src="/journal/img/{a['image']}" alt="{esc(a['image_alt'])}" width="1600" height="1067">{hero_credit(a)}
<div class="jr-body">
{with_photos(a)}
<h2>Questions and answers</h2>
<div class="jr-faq">
{faq}</div>
<div class="jr-cta">
<p>There is a seat for you at our table. The Sicilian Sunday lunch, every day of the week, from March 26 to November 1.</p>
<a class="btn" href="/the-sunday-lunch.html">See the day</a>
<p class="jr-note">Please <a href="mailto:info@slowlifefamilyfarm.com?subject=A%20day%20at%20SlowLife%20Family%20Farm&amp;body=Hello%20Carlo%20and%20Jessie%2C%0D%0A%0D%0AWe%20would%20love%20to%20join%20you%20for%20the%20Sunday%20lunch.%0D%0A%0D%0AWe%20are%20in%20Sicily%20from%20...%20to%20...%0D%0A%0D%0AAll%20the%20days%20we%20could%20come%3A%20%0D%0A%0D%0AAdults%3A%20%0D%0A%0D%0AChildren%2C%20with%20ages%3A%20%0D%0A%0D%0AShared%20table%2C%20or%20a%20private%20day%20just%20for%20us%3A%20%0D%0A%0D%0AWhere%20we%20are%20staying%3A%20%0D%0A%0D%0AWe%20need%20a%20trusted%20taxi%20organized%20%28yes%20%2F%20no%29%3A%20%0D%0A%0D%0AAllergies%2C%20or%20food%20we%20don%27t%20eat%3A%20%0D%0A%0D%0AHow%20we%20found%20you%20%28Google%2C%20Instagram%2C%20a%20friend%29%3A%20%0D%0A%0D%0AOur%20name%3A%20%0D%0A%0D%0AOur%20mobile%20number%2C%20with%20country%20code%3A%20%0D%0A%0D%0ASee%20you%20at%20the%20table%21">email us</a> before you book. We are often full.</p>
</div>
</div>
</article>
</main>
''' + footer
    os.makedirs(os.path.join(ROOT, 'journal', a['slug']), exist_ok=True)
    open(os.path.join(ROOT, 'journal', a['slug'], 'index.html'), 'w', encoding='utf8').write(page)
cards = ''.join(f'''<a class="jr-card" href="/journal/{a['slug']}/">
<img src="/journal/img/{a['image']}" alt="{esc(a['image_alt'])}" loading="lazy" width="1600" height="1067">
<div class="eyebrow">{esc(a['topic'])} · {nice(a['date'])}</div>
<h2>{esc(a['title'])}</h2>
<p>{esc(a['desc'])}</p>
</a>
''' for a in arts)
ititle, idesc = 'Journal: Sicilian Food, Travel and Tradition', 'Notes from our family farm near Noto and Siracusa: what to do in southeast Sicily, how Sicilians cook and eat, and how to plan your days.'
schema = [{"@context": "https://schema.org", "@type": "Blog", "name": "Slowlife Family Farm Journal", "url": SITE + "/journal/", "blogPost": [{"@type": "BlogPosting", "headline": a['title'], "url": f"{SITE}/journal/{a['slug']}/", "datePublished": a['date']} for a in arts]}]
page = HEAD.format(title=esc(ititle), desc=esc(idesc), url=SITE + '/journal/', image=SITE + '/assets/img/hero-pumpkins.jpg', ogtype='website', cssv=CSSV, schema='<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>')
page += header + f'''<main id="main" class="jr jr-index">
<header class="jr-head">
<div class="eyebrow">From the farm</div>
<h1>Journal</h1>
<p class="jr-intro">Notes from our family farm near Noto and Siracusa: what to do in southeast Sicily, how Sicilians cook and eat, and how to plan your days.</p>
</header>
<div class="jr-list">
{cards}</div>
</main>
''' + footer
open(os.path.join(ROOT, 'journal', 'index.html'), 'w', encoding='utf8').write(page)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + f'  <url><loc>{SITE}/journal/</loc><lastmod>{arts[0]["date"]}</lastmod></url>\n' + ''.join(f'  <url><loc>{SITE}/journal/{a["slug"]}/</loc><lastmod>{a.get("updated", a["date"])}</lastmod></url>\n' for a in arts) + '</urlset>\n'
open(os.path.join(ROOT, 'journal', 'sitemap.xml'), 'w').write(sm)
print('built', len(arts), 'articles')
