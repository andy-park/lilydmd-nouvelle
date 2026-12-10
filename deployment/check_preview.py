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
        self.inputs = []
        self.forms = 0
        self.scripts = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("form", "iframe"): self.forms += 1
        if tag == "input": self.inputs.append(a)
        if tag == "script": self.scripts.append(a.get("src"))
        if tag == "html": self.lang = a.get("lang")
        if "id" in a: self.ids.append(a["id"])
        if tag == "a": self.links.append(a.get("href", ""))
        if tag == "meta" and a.get("name") == "robots": self.robots.append(a.get("content", ""))
        for key in ("src", "href"):
            if tag in ("img", "script", "link") and a.get(key): self.assets.append(a[key])
        if a.get("srcset"):
            self.assets.extend(x.strip().split()[0] for x in a["srcset"].split(","))
errors = []
for name, lang, other in [("concept-b-v467.html","en","concept-b-v467-ko.html"),("concept-b-v467-ko.html","ko","concept-b-v467.html")]:
    p = Page()
    p.feed((root / name).read_text(encoding="utf-8"))
    def check(ok, message):
        if not ok: errors.append(name + ": " + message)
    check(p.lang == lang, "incorrect language")
    check(any("noindex" in x for x in p.robots), "missing noindex")
    check(other in p.links, "missing reciprocal language link")
    check("appointment-preview" in p.ids, "missing demo control")
    check(p.forms == 0, "staging must not contain a submission form")
    check(p.scripts == ["js/concept-b-v42.js", "js/concept-b-v464.js"], "unexpected staging script")
    sample = [a for a in p.inputs if a.get("type", "text") not in ("radio", "checkbox")]
    check(len(sample) == 4 and all("disabled" in a for a in p.inputs), "all preview fields must be disabled")
    check(len(p.inputs) == 7, "unexpected staging input controls")
    check(not any(v > 1 for v in Counter(p.ids).values()), "duplicate IDs")
    for href in p.links:
        if href.startswith("#") and len(href)>1: check(href[1:] in p.ids, "broken anchor " + href)
    for asset in p.assets:
        u = urlsplit(asset)
        if not u.scheme and not u.netloc and u.path: check((root / unquote(u.path)).is_file(), "missing asset " + asset)
if errors: raise SystemExit("\n".join(errors))
print("Static preview checks passed.")
