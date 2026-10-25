"""Validate the built Jekyll site using only the Python standard library."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import Counter
import re, json

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / '_site'
errors=[]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links=[];self.ids=[];self.h1=0;self.author=False;self.canonical=False;self.lang='';self.images=[];self.theme_script=False;self.theme_toggle=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='html':self.lang=a.get('lang','')
        if tag=='script' and a.get('src')=='/assets/js/theme-init.js':self.theme_script=True
        if tag=='button' and 'data-theme-toggle' in a:self.theme_toggle=True
        if tag=='h1':self.h1+=1
        if tag in ['a','link'] and a.get('href'):self.links.append(a['href'])
        if tag in ['img','script'] and a.get('src'):self.links.append(a['src'])
        if tag=='img' and 'alt' not in a:self.images.append(a)
        if tag=='a' and a.get('href')=='https://antoniotrento.net/' and 'nofollow' not in a.get('rel',''):self.author=True
        if tag=='link' and a.get('rel')=='canonical':self.canonical=True

pages={}
for p in SITE.rglob('*.html'):
    parsed=Page();text=p.read_text(encoding='utf-8');parsed.feed(text);pages[p]=parsed
    if '{{' in text or '{%' in text:errors.append(f'{p.relative_to(SITE)}: unresolved Liquid')
    if parsed.h1!=1:errors.append(f'{p.relative_to(SITE)}: expected 1 h1, found {parsed.h1}')
    if not parsed.theme_script or not parsed.theme_toggle:errors.append(f'{p.relative_to(SITE)}: missing theme support')
    if parsed.images:errors.append(f'{p.relative_to(SITE)}: images missing alt')
    if not parsed.canonical:errors.append(f'{p.relative_to(SITE)}: no canonical')
    if parsed.lang not in ['it','en']:errors.append(f'{p.relative_to(SITE)}: unexpected language')
    if len(parsed.ids)!=len(set(parsed.ids)):errors.append(f'{p.relative_to(SITE)}: duplicate IDs')
    if p!=SITE/'index.html' and not parsed.author:errors.append(f'{p.relative_to(SITE)}: missing followable author backlink')
    if re.search(r'nessocrm|EspoCRM|helmsman|tailwindcss|fonts.googleapis|cdnjs',text,re.I):errors.append(f'{p.relative_to(SITE)}: inherited content or remote asset')
for p,parsed in pages.items():
    for link in parsed.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=(SITE/unquote(u.path.lstrip('/'))) if u.path.startswith('/') else p.parent/unquote(u.path)
        if not u.path:target=p
        if target.is_dir():target=target/'index.html'
        if not target.exists():errors.append(f'{p.relative_to(SITE)}: missing {link}')
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{p.relative_to(SITE)}: missing anchor {link}')
counts={};languages=Counter()
for p in sorted((ROOT/'_posts').glob('*.md')):
    _,front,body=p.read_text(encoding='utf-8').split('---',2)
    words=len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b",body))
    lang=re.search(r'lang: "(it|en)"',front).group(1)
    languages[lang]+=1;counts[p.name]=words
    if not re.search(r'^image: /assets/images/blog/',front,re.M) or 'image_alt:' not in front:errors.append(f'{p.name}: missing cover metadata')
    if words<4000:errors.append(f'{p.name}: {words} words, minimum 4000')
if languages!=Counter({'it':4,'en':4}):errors.append(f'Expected 4 posts per language: {languages}')
for lang in ['it','en']:
    home=(SITE/lang/'index.html').read_text(encoding='utf-8')
    if 'https://telario.antoniotrento.net' not in home:errors.append(f'{lang}: missing public trial link')
for name in ['feed.xml','sitemap.xml','robots.txt','assets/brand/social.png']:
    if not (SITE/name).is_file():errors.append(f'Missing generated asset {name}')
print(json.dumps({'pages':len(pages),'article_words':counts,'errors':errors},ensure_ascii=False,indent=2))
raise SystemExit(bool(errors))
