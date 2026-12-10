from pathlib import Path
import shutil, runpy, re, json, html as escape
root = Path(__file__).resolve().parents[1]
runpy.run_path(str(root / 'deployment/build_preview.py'))
dist = root / 'preview-dist'
(dist / '_headers').unlink()
for name, ko, form_id in [('index.html', False, '7536562812496118838'), ('ko/index.html', True, '7536569258734519352')]:
    path = dist / name
    html = path.read_text()
    url = 'https://andrewparkny.wixforms.com/f/' + form_id
    title = '진료 예약 신청' if ko else 'Appointment request'

    block = f'<div class="appointment-demo" id="appointment-preview" style="padding:0;border:0;background:transparent;box-shadow:none"><iframe title="{title}" src="{url}" loading="lazy" style="display:block;width:100%;height:700px;border:0" referrerpolicy="no-referrer"></iframe></div>'
    html, count = re.subn(r'<div class="appointment-demo" id="appointment-preview">[\s\S]*?</button></div>', lambda _: block, html)
    assert count == 1 and html.count('<iframe') == 1
    html = html.replace('B4.15', 'B6.2')
    base = 'https://www.lilydmd.com'
    canonical = base + ('/ko/' if ko else '/')
    page_title = '윤새롬 치과 | 뉴욕 퀸즈 플러싱 한인 치과' if ko else 'Nouvelle Dental | Lily Yoon, DMD | Dentist in Flushing, NY'
    description = '뉴욕 퀸즈 플러싱 윤새롬 치과입니다. 일반 및 심미 치과 진료, 보험 안내 및 온라인 진료 예약 신청 서비스를 제공합니다.' if ko else 'Personalized general and cosmetic dentistry in Flushing, Queens. Explore our dental services, accepted insurance plans and request an appointment.'
    html = re.sub(r'<title>.*?</title>', lambda _: '<title>'+escape.escape(page_title)+'</title>', html)
    for attr in ['name="description"', 'property="og:description"', 'name="twitter:description"']:
        html, n = re.subn(r'<meta '+attr+r' content="[^"]*">', lambda _: '<meta '+attr+' content="'+escape.escape(description, quote=True)+'">', html)
        assert n == 1
    for attr in ['property="og:title"', 'name="twitter:title"']:
        html = re.sub(r'<meta '+attr+r' content="[^"]*">', lambda _: '<meta '+attr+' content="'+escape.escape(page_title, quote=True)+'">', html)
    html = re.sub(r'<meta property="og:url" content="[^"]*">', lambda _: '<meta property="og:url" content="'+canonical+'">', html)
    html = html.replace('https://andy-park.github.io/lilydmd-nouvelle/images/socialShare.png', base+'/images/socialShare.png')
    schema = {'@context':'https://schema.org','@type':'Dentist','@id':base+'/#practice','name':'Nouvelle Dental','url':base+'/','telephone':'+1-917-908-0075','image':base+'/images/socialShare.png','address':{'@type':'PostalAddress','streetAddress':'154-08 Northern Boulevard, 2H','addressLocality':'Flushing','addressRegion':'NY','postalCode':'11354','addressCountry':'US'},'openingHours':'Mo-Sa 09:00-17:00'}
    tags = '<link rel="canonical" href="'+canonical+'">\n'
    for lang, suffix in [('en-US','/'),('ko-US','/ko/'),('x-default','/')]:
        tags += '<link rel="alternate" hreflang="'+lang+'" href="'+base+suffix+'">\n'
    tags += '<script type="application/ld+json">'+json.dumps(schema, ensure_ascii=False)+'</script>\n'
    assert html.count('</head>') == 1
    html = html.replace('</head>', tags+'</head>')
    assert 'noindex,nofollow' in html
    path.write_text(html)
    print('PASS integration', name)
# Keep preview non-indexable; publish sitemap and allow crawling only at launch.
(dist / 'robots.txt').write_text('User-agent: *\nAllow: /\n')
# Package only audited runtime files; leave source and rollback scripts intact.
from zipfile import ZipFile, ZIP_DEFLATED
files = [
    'index.html', 'ko/index.html', 'css/site.css', 'js/site.js', 'robots.txt',
    'images/nouvelle-favicon-v2.svg', 'images/socialShare.png',
    'images/brand/urgent-care.svg', 'images/brand/general-dentistry.svg',
    'images/brand/cosmetic-dentistry.svg',
] + [f'images/{stem}-{size}.webp' for stem in ('clinic-3','dmd','clinic-4') for size in (480,768,1200)]
assert len(files) == len(set(files))
for name in files:
    assert (dist / name).is_file(), name
# Fail closed if future source changes introduce new local assets.
for name in ('index.html','ko/index.html','css/site.css','js/site.js'):
    source = (dist / name).read_text()
    for asset in re.findall(r'images/[\w./%+-]+', source):
        assert asset in files, (name, asset)
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import posixpath
class References(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        refs = [attrs[k] for k in ('src','href','poster') if k in attrs]
        refs += [v.strip().split()[0] for v in attrs.get('srcset','').split(',') if v.strip()]
        for ref in refs:
            u = urlsplit(ref)
            if u.scheme or u.netloc or not u.path:
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(self.page), unquote(u.path)))
            assert target in files, (self.page, ref)
for name in ('index.html','ko/index.html'):
    parser = References()
    parser.page = name
    parser.feed((dist / name).read_text())
all_files = [p for p in dist.rglob('*') if p.is_file()]
print('Before:', len(all_files), 'files;', sum(p.stat().st_size for p in all_files), 'uncompressed bytes')
archive = root / 'nouvelle-wix-b62.zip'
with ZipFile(archive, 'w', compression=ZIP_DEFLATED, compresslevel=9) as z:
    for name in sorted(files):
        z.write(dist / name, name)
with ZipFile(archive) as z:
    assert set(z.namelist()) == set(files)
    assert z.testzip() is None
print('After:', len(files), 'files;', sum((dist / n).stat().st_size for n in files), 'uncompressed bytes')
print('ZIP bytes:', archive.stat().st_size)
print('Excluded:', sorted(str(p.relative_to(dist)) for p in all_files if str(p.relative_to(dist)) not in files))
print('Created nouvelle-wix-b62.zip')
