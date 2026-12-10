from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import Counter
root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self): super().__init__();self.tags=[]
 def handle_starttag(self,t,a):self.tags.append((t,dict(a)))
for name,lang,other in [('index.html','en','ko/index.html'),('ko/index.html','ko','../index.html')]:
 path=root/name;p=Page();p.feed(path.read_text()); tags=p.tags
 ids=[a['id'] for t,a in tags if 'id' in a];assert len(ids)==len(set(ids));assert 'appointment-preview' in ids
 assert any(t=='html' and a.get('lang')==lang for t,a in tags)
 assert any(t=='meta' and a.get('name')=='robots' and 'noindex,nofollow' in a.get('content','') for t,a in tags)
 assert not any(t in ('form','iframe') for t,a in tags)
 inputs=[a for t,a in tags if t=='input'];assert len(inputs)==7 and all('disabled' in a for a in inputs)
 assert all('disabled' in a for t,a in tags if t=='button' and 'button' in a.get('class','').split())
 assert [a.get('src') for t,a in tags if t=='script']==[('' if lang=='en' else '../')+'js/site.js']
 assert any(t=='a' and a.get('href')==other for t,a in tags)
 for t,a in tags:
  refs=[a[k] for k in ('src','href') if k in a]+[v.strip().split()[0] for v in a.get('srcset','').split(',') if v.strip()]
  for ref in refs:
   u=urlsplit(ref)
   if u.scheme or u.netloc:continue
   if u.path:assert (path.parent/unquote(u.path)).is_file(),(name,ref)
   elif u.fragment:assert u.fragment in ids,(name,ref)
 print('PASS',name)
