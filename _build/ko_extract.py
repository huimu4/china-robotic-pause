import json, re, sys
from html.parser import HTMLParser

BLOCK = {'h1','h2','h3','p','li','td','th','blockquote'}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.cur = None
        self.buf = []
        self.out = []
        self.title = ''
        self.desc = ''
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script','style','nav','header','footer'):
            self.skip += 1
        if tag == 'title':
            self.in_title = True
        if tag == 'meta' and a.get('name') == 'description':
            self.desc = a.get('content','')
        if tag in BLOCK and not self.skip:
            self.cur = tag
            self.buf = []
    def handle_data(self, d):
        if self.in_title:
            self.title += d
        if self.cur and not self.skip:
            self.buf.append(d)
    def handle_endtag(self, tag):
        if tag in ('script','style','nav','header','footer') and self.skip:
            self.skip -= 1
        if tag == 'title':
            self.in_title = False
        if tag == self.cur:
            t = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
            if t:
                self.out.append((tag, t))
            self.cur = None
            self.buf = []

def extract(path):
    html = open(path, encoding='utf-8', errors='replace').read()
    p = P(); p.feed(html)
    return {'title': re.sub(r'\s+',' ',p.title).strip(), 'desc': p.desc, 'blocks': p.out}

for path in sys.argv[1:]:
    d = extract(path)
    print('='*80)
    print('FILE:', path.split('\\')[-1])
    print('TITLE:', d['title'])
    print('DESC:', d['desc'])
    for tag, t in d['blocks']:
        print(f'[{tag}] {t}')