"""Static preview checks; no network, patient data or dependencies."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from collections import Counter
root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.assets = []
        self.robots = []
        self.lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang")
        if "id" in a: self.ids.append(a["id"])
        if tag == "a": self.links.append(a.get("href", ""))
        if tag == "meta" and a.get("name") == "robots": self.robots.append(a.get("content", ""))
        for key in ("src", "href"):
            if tag in ("img", "script", "link") and a.get(key): self.assets.append(a[key])
        if a.get("srcset"):
            self.assets.extend(x.strip().split()[0] for x in a["srcset"].split(","))
errors = []
for name, lang, other in [("concept-b-v41.html","en","concept-b-v41-ko.html"),("concept-b-v41-ko.html","ko","concept-b-v41.html")]:
    p = Page()
    p.feed((root / name).read_text(encoding="utf-8"))
    def check(ok, message):
        if not ok: errors.append(name + ": " + message)
    check(p.lang == lang, "incorrect language")
    check(any("noindex" in x for x in p.robots), "missing noindex")
    check(other in p.links, "missing reciprocal language link")
    check("demo-submit" in p.ids, "missing demo control")
    check(not any(v > 1 for v in Counter(p.ids).values()), "duplicate IDs")
    for href in p.links:
        if href.startswith("#") and len(href)>1: check(href[1:] in p.ids, "broken anchor " + href)
    for asset in p.assets:
        u = urlsplit(asset)
        if not u.scheme and not u.netloc and u.path: check((root / unquote(u.path)).is_file(), "missing asset " + asset)
if errors: raise SystemExit("\n".join(errors))
print("Static preview checks passed.")
